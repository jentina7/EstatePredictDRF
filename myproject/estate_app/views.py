from rest_framework import viewsets, generics, status, views
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from .pagination import CustomPagination
from .serializers import *
from django_filters.rest_framework import DjangoFilterBackend
from .filters import PropertyFilter
from rest_framework_simplejwt.tokens import RefreshToken
from .permissions import CheckUser, CheckOwnerProperty, OwnerForReviews
import joblib
from django.conf import settings
import os

model_path = os.path.join(settings.BASE_DIR, 'model (1).pkl')
model = joblib.load(model_path)


scaler_path = os.path.join(settings.BASE_DIR, 'scaler (1).pkl')
scaler = joblib.load(scaler_path)



class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializers

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status= status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    serializer_class = LogoutSerializer
    def post(self, request, *args, **kwargs):
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return Response({"detail": "Refresh токен отсутствует."}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail": "Вы вышли из системы."}, status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response({"detail": "Ошибка обработки токена."}, status=status.HTTP_400_BAD_REQUEST)


class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializer


class UserProfileRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class PropertyListAPIView(generics.ListAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PropertyFilter
    pagination_class = CustomPagination


class PropertyRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PropertyFilter
    pagination_class = CustomPagination
    permission_classes = [CheckUser, CheckOwnerProperty]


class ReviewViewSets(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [OwnerForReviews]


Neighborhoods = [
    'Veenker', 'Crawfor', 'NoRidge', 'Mitchel', 'Somerst', 'NWAmes', 'OldTown', 'BrkSide', 'Sawyer', 'NridgHt', 'NAmes', 'SawyerW',
    'IDOTRR',  'MeadowV', 'Edwards', 'Timber', 'Gilbert',  'StoneBr',  'ClearCr',  'NPkVill',  'Blmngtn', 'BrDale', 'SWISU', 'Blueste'
]


class PredictPrice(views.APIView):
    def post(self, request):
        instance = PredictPriceSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_nei = data.get('Neighborhood')
            nei1_0 = [1 if new_nei == name else 0 for name in Neighborhoods]

            features = [data['GrLivArea'],
                        data['YearBuilt'],
                        data['GarageCars'],
                        data['TotalBsmtSF'],
                        data['FullBath'],
                        data['OverallQual'],
                        ] + nei1_0
            scaler_data = scaler.transform([features])
            pred = model.predict(scaler_data)[0]

            house = instance.save(predicted_price=round(pred))

            return Response ({'Predict Price': round(pred),
                              'data': PredictPriceSerializer(house).data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400_BAD_REQUEST)