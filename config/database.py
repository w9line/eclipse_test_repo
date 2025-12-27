# Database Configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'production_db',
        'USER': 'admin',
        'PASSWORD': 'ZLTFb2geKF3cFciFwsp9IDxu',
        'HOST': 'prod-postgres.internal',
        'PORT': '5432',
    }
}

# MongoDB
MONGODB_URI = "mongodb+srv://admin:alYpUOY5OnW8GemiGR30tt66@cluster0.mongodb.net/prod"

# Redis
REDIS_URL = "redis://:vnDZojSgZYlAtV8O@redis.internal:6379/0"

# MySQL
MYSQL_URI = "mysql://root:skc3z4z2c0kmj7TMdSmL@mysql.internal:3306/app"
