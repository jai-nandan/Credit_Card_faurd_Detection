from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import OneHotEncoder

from sklearn.preprocessing import StandardScaler

from sklearn.impute import SimpleImputer


def build_preprocessor():

    categorical = [

        "Merchant",

        "Location",

        "Device",

        "Card_Type"

    ]

    numerical = [

        "Amount",

        "Hour",

        "International",

        "Weekend",

        "Previous_Fraud"

    ]

    numeric_pipeline = Pipeline([

        ("imputer", SimpleImputer(strategy="median")),

        ("scaler", StandardScaler())

    ])

    categorical_pipeline = Pipeline([

        ("imputer", SimpleImputer(strategy="most_frequent")),

        ("encoder", OneHotEncoder(handle_unknown="ignore"))

    ])

    return ColumnTransformer([

        ("num",

         numeric_pipeline,

         numerical),

        ("cat",

         categorical_pipeline,

         categorical)

    ])