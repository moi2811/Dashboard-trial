{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "b0381217-3268-4d6e-96c8-391fe24c8a0b",
   "metadata": {},
   "source": [
    "## **Objective**"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a597cd8a-b7b6-4fe4-a88e-54d06827a1ca",
   "metadata": {},
   "source": [
    "1. Monitor how the monthly sales performance changes across the years (from 2020 through early 2025).\n",
    "2. Determine which product types are driving top-line growth and which ones are underperforming.\n",
    "3. Understand where customers live and which platforms they prefer to use when purchasing products.\n",
    "4. Track product quality and operational risk by isolating products or regions with unusually high return rates."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "93b638ef-3a1d-427a-87de-84e851007b23",
   "metadata": {},
   "source": [
    "## **Data Cleaning**"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "2a408b72-96fc-4ee1-b548-188beb3ff11f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "            Date        Product Name     Category  Units Sold  Price  Revenue  \\\n",
      "0     2020-01-06        Whey Protein      Protein         143  31.98  4573.14   \n",
      "1     2020-01-06           Vitamin C      Vitamin         139  42.51  5908.89   \n",
      "2     2020-01-06            Fish Oil        Omega         161  12.91  2078.51   \n",
      "3     2020-01-06        Multivitamin      Vitamin         140  16.07  2249.80   \n",
      "4     2020-01-06         Pre-Workout  Performance         157  35.47  5568.79   \n",
      "...          ...                 ...          ...         ...    ...      ...   \n",
      "4379  2025-03-31           Melatonin    Sleep Aid         160  47.79  7646.40   \n",
      "4380  2025-03-31              Biotin      Vitamin         154  38.12  5870.48   \n",
      "4381  2025-03-31   Green Tea Extract   Fat Burner         139  20.40  2835.60   \n",
      "4382  2025-03-31     Iron Supplement      Mineral         154  18.31  2819.74   \n",
      "4383  2025-03-31  Electrolyte Powder    Hydration         178  39.12  6963.36   \n",
      "\n",
      "      Discount  Units Returned Location Platform  \n",
      "0         0.03               2   Canada  Walmart  \n",
      "1         0.04               0       UK   Amazon  \n",
      "2         0.25               0   Canada   Amazon  \n",
      "3         0.08               0   Canada  Walmart  \n",
      "4         0.25               3   Canada    iHerb  \n",
      "...        ...             ...      ...      ...  \n",
      "4379      0.21               1      USA    iHerb  \n",
      "4380      0.22               1       UK  Walmart  \n",
      "4381      0.12               3      USA    iHerb  \n",
      "4382      0.23               2   Canada   Amazon  \n",
      "4383      0.23               0       UK    iHerb  \n",
      "\n",
      "[4384 rows x 10 columns]\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "df = pd.read_csv(\"Supplement_Sales_Weekly_Expanded.csv\")\n",
    "print(df)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "c56198a4-43c3-4076-8b56-a5e86ff27c4e",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Date</th>\n",
       "      <th>Product Name</th>\n",
       "      <th>Category</th>\n",
       "      <th>Units Sold</th>\n",
       "      <th>Price</th>\n",
       "      <th>Revenue</th>\n",
       "      <th>Discount</th>\n",
       "      <th>Units Returned</th>\n",
       "      <th>Location</th>\n",
       "      <th>Platform</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Whey Protein</td>\n",
       "      <td>Protein</td>\n",
       "      <td>143</td>\n",
       "      <td>31.98</td>\n",
       "      <td>4573.14</td>\n",
       "      <td>0.03</td>\n",
       "      <td>2</td>\n",
       "      <td>Canada</td>\n",
       "      <td>Walmart</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Vitamin C</td>\n",
       "      <td>Vitamin</td>\n",
       "      <td>139</td>\n",
       "      <td>42.51</td>\n",
       "      <td>5908.89</td>\n",
       "      <td>0.04</td>\n",
       "      <td>0</td>\n",
       "      <td>UK</td>\n",
       "      <td>Amazon</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Fish Oil</td>\n",
       "      <td>Omega</td>\n",
       "      <td>161</td>\n",
       "      <td>12.91</td>\n",
       "      <td>2078.51</td>\n",
       "      <td>0.25</td>\n",
       "      <td>0</td>\n",
       "      <td>Canada</td>\n",
       "      <td>Amazon</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Multivitamin</td>\n",
       "      <td>Vitamin</td>\n",
       "      <td>140</td>\n",
       "      <td>16.07</td>\n",
       "      <td>2249.80</td>\n",
       "      <td>0.08</td>\n",
       "      <td>0</td>\n",
       "      <td>Canada</td>\n",
       "      <td>Walmart</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Pre-Workout</td>\n",
       "      <td>Performance</td>\n",
       "      <td>157</td>\n",
       "      <td>35.47</td>\n",
       "      <td>5568.79</td>\n",
       "      <td>0.25</td>\n",
       "      <td>3</td>\n",
       "      <td>Canada</td>\n",
       "      <td>iHerb</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>...</th>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4379</th>\n",
       "      <td>2025-03-31</td>\n",
       "      <td>Melatonin</td>\n",
       "      <td>Sleep Aid</td>\n",
       "      <td>160</td>\n",
       "      <td>47.79</td>\n",
       "      <td>7646.40</td>\n",
       "      <td>0.21</td>\n",
       "      <td>1</td>\n",
       "      <td>USA</td>\n",
       "      <td>iHerb</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4380</th>\n",
       "      <td>2025-03-31</td>\n",
       "      <td>Biotin</td>\n",
       "      <td>Vitamin</td>\n",
       "      <td>154</td>\n",
       "      <td>38.12</td>\n",
       "      <td>5870.48</td>\n",
       "      <td>0.22</td>\n",
       "      <td>1</td>\n",
       "      <td>UK</td>\n",
       "      <td>Walmart</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4381</th>\n",
       "      <td>2025-03-31</td>\n",
       "      <td>Green Tea Extract</td>\n",
       "      <td>Fat Burner</td>\n",
       "      <td>139</td>\n",
       "      <td>20.40</td>\n",
       "      <td>2835.60</td>\n",
       "      <td>0.12</td>\n",
       "      <td>3</td>\n",
       "      <td>USA</td>\n",
       "      <td>iHerb</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4382</th>\n",
       "      <td>2025-03-31</td>\n",
       "      <td>Iron Supplement</td>\n",
       "      <td>Mineral</td>\n",
       "      <td>154</td>\n",
       "      <td>18.31</td>\n",
       "      <td>2819.74</td>\n",
       "      <td>0.23</td>\n",
       "      <td>2</td>\n",
       "      <td>Canada</td>\n",
       "      <td>Amazon</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4383</th>\n",
       "      <td>2025-03-31</td>\n",
       "      <td>Electrolyte Powder</td>\n",
       "      <td>Hydration</td>\n",
       "      <td>178</td>\n",
       "      <td>39.12</td>\n",
       "      <td>6963.36</td>\n",
       "      <td>0.23</td>\n",
       "      <td>0</td>\n",
       "      <td>UK</td>\n",
       "      <td>iHerb</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "<p>4384 rows × 10 columns</p>\n",
       "</div>"
      ],
      "text/plain": [
       "            Date        Product Name     Category  Units Sold  Price  Revenue  \\\n",
       "0     2020-01-06        Whey Protein      Protein         143  31.98  4573.14   \n",
       "1     2020-01-06           Vitamin C      Vitamin         139  42.51  5908.89   \n",
       "2     2020-01-06            Fish Oil        Omega         161  12.91  2078.51   \n",
       "3     2020-01-06        Multivitamin      Vitamin         140  16.07  2249.80   \n",
       "4     2020-01-06         Pre-Workout  Performance         157  35.47  5568.79   \n",
       "...          ...                 ...          ...         ...    ...      ...   \n",
       "4379  2025-03-31           Melatonin    Sleep Aid         160  47.79  7646.40   \n",
       "4380  2025-03-31              Biotin      Vitamin         154  38.12  5870.48   \n",
       "4381  2025-03-31   Green Tea Extract   Fat Burner         139  20.40  2835.60   \n",
       "4382  2025-03-31     Iron Supplement      Mineral         154  18.31  2819.74   \n",
       "4383  2025-03-31  Electrolyte Powder    Hydration         178  39.12  6963.36   \n",
       "\n",
       "      Discount  Units Returned Location Platform  \n",
       "0         0.03               2   Canada  Walmart  \n",
       "1         0.04               0       UK   Amazon  \n",
       "2         0.25               0   Canada   Amazon  \n",
       "3         0.08               0   Canada  Walmart  \n",
       "4         0.25               3   Canada    iHerb  \n",
       "...        ...             ...      ...      ...  \n",
       "4379      0.21               1      USA    iHerb  \n",
       "4380      0.22               1       UK  Walmart  \n",
       "4381      0.12               3      USA    iHerb  \n",
       "4382      0.23               2   Canada   Amazon  \n",
       "4383      0.23               0       UK    iHerb  \n",
       "\n",
       "[4384 rows x 10 columns]"
      ]
     },
     "execution_count": 19,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.drop_duplicates(inplace=True)\n",
    "df"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "143b43e0-6f75-4493-ad1a-e20198e82ddd",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.core.frame.DataFrame'>\n",
      "RangeIndex: 4384 entries, 0 to 4383\n",
      "Data columns (total 10 columns):\n",
      " #   Column          Non-Null Count  Dtype         \n",
      "---  ------          --------------  -----         \n",
      " 0   Date            4384 non-null   datetime64[ns]\n",
      " 1   Product Name    4384 non-null   object        \n",
      " 2   Category        4384 non-null   object        \n",
      " 3   Units Sold      4384 non-null   int64         \n",
      " 4   Price           4384 non-null   float64       \n",
      " 5   Revenue         4384 non-null   float64       \n",
      " 6   Discount        4384 non-null   float64       \n",
      " 7   Units Returned  4384 non-null   int64         \n",
      " 8   Location        4384 non-null   object        \n",
      " 9   Platform        4384 non-null   object        \n",
      "dtypes: datetime64[ns](1), float64(3), int64(2), object(4)\n",
      "memory usage: 342.6+ KB\n"
     ]
    }
   ],
   "source": [
    "df['Date'] = pd.to_datetime(df['Date'],errors='coerce' )\n",
    "df.info()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 24,
   "id": "5586162a-09ad-4cbe-9882-da6e3e348bb6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.core.frame.DataFrame'>\n",
      "RangeIndex: 4384 entries, 0 to 4383\n",
      "Data columns (total 16 columns):\n",
      " #   Column           Non-Null Count  Dtype         \n",
      "---  ------           --------------  -----         \n",
      " 0   Date             4384 non-null   datetime64[ns]\n",
      " 1   Product Name     4384 non-null   object        \n",
      " 2   Category         4384 non-null   object        \n",
      " 3   Units Sold       4384 non-null   int64         \n",
      " 4   Price            4384 non-null   float64       \n",
      " 5   Revenue          4384 non-null   float64       \n",
      " 6   Discount         4384 non-null   float64       \n",
      " 7   Units Returned   4384 non-null   int64         \n",
      " 8   Location         4384 non-null   object        \n",
      " 9   Platform         4384 non-null   object        \n",
      " 10  Year             4384 non-null   int32         \n",
      " 11  Month            4384 non-null   int32         \n",
      " 12  Year Month       4384 non-null   object        \n",
      " 13  Year Month Date  4384 non-null   datetime64[ns]\n",
      " 14  Net Revenue      4384 non-null   float64       \n",
      " 15  Return Rate      4384 non-null   float64       \n",
      "dtypes: datetime64[ns](2), float64(5), int32(2), int64(2), object(5)\n",
      "memory usage: 513.9+ KB\n"
     ]
    }
   ],
   "source": [
    "df.info()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 26,
   "id": "b46040ee-53c9-474d-9882-52e6c9df8709",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Date</th>\n",
       "      <th>Product Name</th>\n",
       "      <th>Category</th>\n",
       "      <th>Units Sold</th>\n",
       "      <th>Price</th>\n",
       "      <th>Revenue</th>\n",
       "      <th>Discount</th>\n",
       "      <th>Units Returned</th>\n",
       "      <th>Location</th>\n",
       "      <th>Platform</th>\n",
       "      <th>Year</th>\n",
       "      <th>Month</th>\n",
       "      <th>Year Month</th>\n",
       "      <th>Year Month Date</th>\n",
       "      <th>Net Revenue</th>\n",
       "      <th>Return Rate</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Whey Protein</td>\n",
       "      <td>Protein</td>\n",
       "      <td>143</td>\n",
       "      <td>31.98</td>\n",
       "      <td>4573.14</td>\n",
       "      <td>0.03</td>\n",
       "      <td>2</td>\n",
       "      <td>Canada</td>\n",
       "      <td>Walmart</td>\n",
       "      <td>2020</td>\n",
       "      <td>1</td>\n",
       "      <td>2020-01</td>\n",
       "      <td>2020-01-01</td>\n",
       "      <td>4435.9458</td>\n",
       "      <td>0.013986</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Vitamin C</td>\n",
       "      <td>Vitamin</td>\n",
       "      <td>139</td>\n",
       "      <td>42.51</td>\n",
       "      <td>5908.89</td>\n",
       "      <td>0.04</td>\n",
       "      <td>0</td>\n",
       "      <td>UK</td>\n",
       "      <td>Amazon</td>\n",
       "      <td>2020</td>\n",
       "      <td>1</td>\n",
       "      <td>2020-01</td>\n",
       "      <td>2020-01-01</td>\n",
       "      <td>5672.5344</td>\n",
       "      <td>0.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Fish Oil</td>\n",
       "      <td>Omega</td>\n",
       "      <td>161</td>\n",
       "      <td>12.91</td>\n",
       "      <td>2078.51</td>\n",
       "      <td>0.25</td>\n",
       "      <td>0</td>\n",
       "      <td>Canada</td>\n",
       "      <td>Amazon</td>\n",
       "      <td>2020</td>\n",
       "      <td>1</td>\n",
       "      <td>2020-01</td>\n",
       "      <td>2020-01-01</td>\n",
       "      <td>1558.8825</td>\n",
       "      <td>0.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Multivitamin</td>\n",
       "      <td>Vitamin</td>\n",
       "      <td>140</td>\n",
       "      <td>16.07</td>\n",
       "      <td>2249.80</td>\n",
       "      <td>0.08</td>\n",
       "      <td>0</td>\n",
       "      <td>Canada</td>\n",
       "      <td>Walmart</td>\n",
       "      <td>2020</td>\n",
       "      <td>1</td>\n",
       "      <td>2020-01</td>\n",
       "      <td>2020-01-01</td>\n",
       "      <td>2069.8160</td>\n",
       "      <td>0.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>2020-01-06</td>\n",
       "      <td>Pre-Workout</td>\n",
       "      <td>Performance</td>\n",
       "      <td>157</td>\n",
       "      <td>35.47</td>\n",
       "      <td>5568.79</td>\n",
       "      <td>0.25</td>\n",
       "      <td>3</td>\n",
       "      <td>Canada</td>\n",
       "      <td>iHerb</td>\n",
       "      <td>2020</td>\n",
       "      <td>1</td>\n",
       "      <td>2020-01</td>\n",
       "      <td>2020-01-01</td>\n",
       "      <td>4176.5925</td>\n",
       "      <td>0.019108</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "        Date  Product Name     Category  Units Sold  Price  Revenue  Discount  \\\n",
       "0 2020-01-06  Whey Protein      Protein         143  31.98  4573.14      0.03   \n",
       "1 2020-01-06     Vitamin C      Vitamin         139  42.51  5908.89      0.04   \n",
       "2 2020-01-06      Fish Oil        Omega         161  12.91  2078.51      0.25   \n",
       "3 2020-01-06  Multivitamin      Vitamin         140  16.07  2249.80      0.08   \n",
       "4 2020-01-06   Pre-Workout  Performance         157  35.47  5568.79      0.25   \n",
       "\n",
       "   Units Returned Location Platform  Year  Month Year Month Year Month Date  \\\n",
       "0               2   Canada  Walmart  2020      1    2020-01      2020-01-01   \n",
       "1               0       UK   Amazon  2020      1    2020-01      2020-01-01   \n",
       "2               0   Canada   Amazon  2020      1    2020-01      2020-01-01   \n",
       "3               0   Canada  Walmart  2020      1    2020-01      2020-01-01   \n",
       "4               3   Canada    iHerb  2020      1    2020-01      2020-01-01   \n",
       "\n",
       "   Net Revenue  Return Rate  \n",
       "0    4435.9458     0.013986  \n",
       "1    5672.5344     0.000000  \n",
       "2    1558.8825     0.000000  \n",
       "3    2069.8160     0.000000  \n",
       "4    4176.5925     0.019108  "
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Rows, Columns: (4384, 16)\n",
      "Date range: 2020-01-06 00:00:00 to 2025-03-31 00:00:00\n"
     ]
    }
   ],
   "source": [
    "df = pd.read_csv(\"Supplement_Sales_Weekly_Expanded.csv\")\n",
    "df.columns = [c.strip() for c in df.columns]\n",
    "\n",
    "df[\"Date\"] = pd.to_datetime(df[\"Date\"], errors=\"coerce\")\n",
    "df[\"Year\"] = df[\"Date\"].dt.year\n",
    "df[\"Month\"] = df[\"Date\"].dt.month\n",
    "df[\"Year Month\"] = df[\"Date\"].dt.to_period(\"M\").astype(str)\n",
    "df[\"Year Month Date\"] = df[\"Date\"].dt.to_period(\"M\").dt.to_timestamp()\n",
    "\n",
    "for col in [\"Units Sold\", \"Price\", \"Revenue\", \"Discount\", \"Units Returned\"]:\n",
    "    df[col] = pd.to_numeric(df[col], errors=\"coerce\")\n",
    "\n",
    "df[\"Net Revenue\"] = df[\"Revenue\"] * (1 - df[\"Discount\"])\n",
    "df[\"Return Rate\"] = np.where(df[\"Units Sold\"] > 0, df[\"Units Returned\"] / df[\"Units Sold\"], np.nan)\n",
    "\n",
    "display(df.head())\n",
    "print(\"Rows, Columns:\", df.shape)\n",
    "print(\"Date range:\", df[\"Date\"].min(), \"to\", df[\"Date\"].max())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "cd43672b-4c47-4888-ae64-4146ac662ec2",
   "metadata": {},
   "source": [
    "## **Aggregating Data**"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 27,
   "id": "2d0823a1-d550-45f2-acaa-0668062eddb2",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\HP\\AppData\\Local\\Temp\\ipykernel_25936\\1869836468.py:70: FutureWarning: DataFrameGroupBy.apply operated on the grouping columns. This behavior is deprecated, and in a future version of pandas the grouping columns will be excluded from the operation. Either pass `include_groups=False` to exclude the groupings or explicitly select the grouping columns after groupby to silence this warning.\n",
      "  .apply(lambda x: x[\"Net_Revenue\"].iloc[-1] - x[\"Net_Revenue\"].iloc[0] if len(x) > 1 else np.nan)\n"
     ]
    }
   ],
   "source": [
    "monthly_sales = (\n",
    "    df.groupby(\"Year Month\", as_index=False)\n",
    "      .agg(\n",
    "          Gross_Revenue=(\"Revenue\", \"sum\"),\n",
    "          Net_Revenue=(\"Net Revenue\", \"sum\")\n",
    "      )\n",
    ")\n",
    "monthly_sales[\"Year Month Date\"] = pd.to_datetime(monthly_sales[\"Year Month\"])\n",
    "\n",
    "annual_sales = (\n",
    "    df.groupby(\"Year\", as_index=False)\n",
    "      .agg(\n",
    "          Gross_Revenue=(\"Revenue\", \"sum\"),\n",
    "          Net_Revenue=(\"Net Revenue\", \"sum\")\n",
    "      )\n",
    ")\n",
    "\n",
    "product_perf = (\n",
    "    df.groupby([\"Product Name\", \"Category\"], as_index=False)\n",
    "      .agg(\n",
    "          Total_Revenue=(\"Revenue\", \"sum\"),\n",
    "          Total_Units_Sold=(\"Units Sold\", \"sum\"),\n",
    "          Total_Net_Revenue=(\"Net Revenue\", \"sum\")\n",
    "      )\n",
    ")\n",
    "\n",
    "category_year = (\n",
    "    df.groupby([\"Year\", \"Category\"], as_index=False)\n",
    "      .agg(Revenue=(\"Revenue\", \"sum\"))\n",
    ")\n",
    "\n",
    "location_platform = (\n",
    "    df.groupby([\"Location\", \"Platform\"], as_index=False)\n",
    "      .agg(\n",
    "          Revenue=(\"Revenue\", \"sum\"),\n",
    "          Units_Sold=(\"Units Sold\", \"sum\")\n",
    "      )\n",
    ")\n",
    "\n",
    "platform_share = (\n",
    "    df.groupby(\"Platform\", as_index=False)\n",
    "      .agg(Revenue=(\"Revenue\", \"sum\"))\n",
    ")\n",
    "\n",
    "return_product = (\n",
    "    df.groupby(\"Product Name\", as_index=False)\n",
    "      .agg(Average_Return_Rate=(\"Return Rate\", \"mean\"))\n",
    "      .sort_values(\"Average_Return_Rate\", ascending=False)\n",
    ")\n",
    "\n",
    "return_location = (\n",
    "    df.groupby([\"Product Name\", \"Location\"], as_index=False)\n",
    "      .agg(Average_Return_Rate=(\"Return Rate\", \"mean\"),\n",
    "           Avg_Units_Sold=(\"Units Sold\", \"mean\"),\n",
    "           Avg_Units_Returned=(\"Units Returned\", \"mean\"))\n",
    ")\n",
    "\n",
    "high_return_flags = return_location[return_location[\"Average_Return_Rate\"] > 0.03].sort_values(\n",
    "    \"Average_Return_Rate\", ascending=False\n",
    ")\n",
    "\n",
    "product_trend = (\n",
    "    df.groupby([\"Year\", \"Product Name\"], as_index=False)\n",
    "      .agg(Net_Revenue=(\"Net Revenue\", \"sum\"))\n",
    ")\n",
    "\n",
    "product_trend_change = (\n",
    "    product_trend.sort_values([\"Product Name\", \"Year\"])\n",
    "    .groupby(\"Product Name\")\n",
    "    .apply(lambda x: x[\"Net_Revenue\"].iloc[-1] - x[\"Net_Revenue\"].iloc[0] if len(x) > 1 else np.nan)\n",
    "    .reset_index(name=\"Net_Revenue_Change\")\n",
    "    .sort_values(\"Net_Revenue_Change\")\n",
    ")\n",
    "df.dropna(subset=[\"Date\", \"Revenue\", \"Return Rate\"], inplace=True)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 28,
   "id": "b8bd9434-2e82-4569-8627-2fe07af48f2d",
   "metadata": {},
   "outputs": [],
   "source": [
    "top5_products = product_perf.sort_values(\"Total_Revenue\", ascending=False).head(5)\n",
    "bottom5_products = product_perf.sort_values(\"Total_Revenue\", ascending=True).head(5)\n",
    "top10_return_products = return_product.head(10)\n",
    "\n",
    "category_pivot = category_year.pivot(index=\"Year\", columns=\"Category\", values=\"Revenue\").fillna(0)\n",
    "locplat_pivot = df.pivot_table(index=\"Location\", columns=\"Platform\", values=\"Revenue\", aggfunc=\"sum\", fill_value=0)\n",
    "ret_heat = df.pivot_table(index=\"Product Name\", columns=\"Location\", values=\"Return Rate\", aggfunc=\"mean\")\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 29,
   "id": "6cdce52d-d40e-41b8-8581-2df5c64f96b4",
   "metadata": {},
   "outputs": [],
   "source": [
    "df.to_csv('clean_data.csv', index=False)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "32f599fc-32ff-4676-abdd-621e874da3c7",
   "metadata": {},
   "source": [
    "**1. Monitor how the monthly sales performance changes across the years (from 2020 through early 2025).**"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 35,
   "id": "e2b27fd1-8c73-40f6-840b-ddfd2d9de783",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import streamlit as st\n",
    "df = pd.read_csv('clean_data.csv')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 36,
   "id": "9482ddf0-c678-4e69-bdbd-ae41b9c6739e",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-06-06 16:17:45.503 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:46.442 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:46.443 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:46.444 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 36,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "fig, axs = plt.subplots(2, 1, figsize=(16, 10))\n",
    "\n",
    "axs[0].plot(monthly_sales[\"Year Month Date\"], monthly_sales[\"Gross_Revenue\"], label=\"Gross Revenue\", linewidth=2.2)\n",
    "axs[0].plot(monthly_sales[\"Year Month Date\"], monthly_sales[\"Net_Revenue\"], label=\"Net Revenue\", linewidth=2.2)\n",
    "axs[0].set_title(\"Monthly Gross vs Net Revenue\")\n",
    "axs[0].set_xlabel(\"Month\")\n",
    "axs[0].set_ylabel(\"Revenue\")\n",
    "axs[0].legend()\n",
    "axs[0].grid(True, alpha=0.3)\n",
    "\n",
    "sns.barplot(data=annual_sales, x=\"Year\", y=\"Gross_Revenue\", ax=axs[1], color=\"#4C72B0\")\n",
    "axs[1].set_title(\"Annual Gross Revenue\")\n",
    "axs[1].set_xlabel(\"Year\")\n",
    "axs[1].set_ylabel(\"Revenue\")\n",
    "axs[1].grid(True, axis=\"y\", alpha=0.3)\n",
    "\n",
    "plt.tight_layout()\n",
    "st.pyplot(fig)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "1beae473-cd16-4a6a-81b5-59f915774ab4",
   "metadata": {},
   "source": [
    "Monthly sales performance showed regular fluctuations from 2020 to early 2025, with several peaks and dips throughout the period. Despite these variations, the overall revenue trend remained relatively stable, and gross revenue consistently exceeded net revenue. However, the lower revenue in 2025, as shown in both graphs, is expected because the year is not yet complete."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "67f19d87-6c37-4b33-bc11-400d6e011673",
   "metadata": {},
   "source": [
    "**2. Determine which product types are driving top-line growth and which ones are underperforming.**"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 37,
   "id": "e8077a3d-7c5f-4b7d-b73b-b671dde63e4a",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-06-06 16:17:56.370 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:57.053 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:57.054 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:57.055 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 37,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "fig, axs = plt.subplots(1, 2, figsize=(18, 6))\n",
    "\n",
    "top5_net = product_perf.sort_values(\"Total_Net_Revenue\", ascending=False).head(5).copy()\n",
    "top5_net = top5_net[::-1]  # reverse for nicer horizontal plotting (largest on top)\n",
    "\n",
    "axs[0].barh(top5_net[\"Product Name\"], top5_net[\"Total_Net_Revenue\"], color=\"#55A868\")\n",
    "axs[0].set_title(\"Top 5 Products by Total Net Revenue\")\n",
    "axs[0].set_xlabel(\"Total Net Revenue\")\n",
    "axs[0].set_ylabel(\"Product\")\n",
    "axs[0].grid(True, axis=\"x\", alpha=0.3)\n",
    "\n",
    "sns.barplot(\n",
    "    data=product_trend_change.head(10),\n",
    "    y=\"Product Name\",\n",
    "    x=\"Net_Revenue_Change\",\n",
    "    ax=axs[1],\n",
    "    color=\"#DD8452\"\n",
    ")\n",
    "axs[1].set_title(\"Underperforming Products by Net Revenue Change\")\n",
    "axs[1].set_xlabel(\"Net Revenue Change (Last - First Year)\")\n",
    "axs[1].set_ylabel(\"Product\")\n",
    "axs[1].grid(True, axis=\"x\", alpha=0.3)\n",
    "\n",
    "plt.tight_layout()\n",
    "st.pyplot(fig)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "2b5213c4-e4ac-4d2f-9280-b064f5734ba5",
   "metadata": {},
   "source": [
    "-> Top-line growth\n",
    "The bar graph shows top 5 supplement products by total net revenue. All of top 5 supplement products are shows slightly difference in total net revenue. The top product that driving the top-line growth is Biotine. \n",
    "\n",
    "-> Underperforming Product \n",
    "The bar graph shows that underperfoming products by net revenue change. We can conclude that Pre-Workout products showed the weakest performance, with the greatest decrease in net revenue among all products meanwhile Magnesium products showed that the most performing product. "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "fdce85fa-a6ac-49a3-bb28-26e9666eb5ff",
   "metadata": {},
   "source": [
    "**3. Understand where customers live and which platforms they prefer to use when purchasing products.**"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 38,
   "id": "4b632685-b641-48e1-895d-d6b346c7d9bf",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-06-06 16:17:59.411 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:59.992 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:59.993 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:17:59.994 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 38,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "fig, axs = plt.subplots(1, 2, figsize=(16, 6))\n",
    "\n",
    "platform_colors = {\n",
    "    \"Amazon\": \"#4C72B0\",\n",
    "    \"Walmart\": \"#DD8452\",\n",
    "    \"iHerb\": \"#55A868\"\n",
    "}\n",
    "\n",
    "sns.barplot(\n",
    "    data=location_platform,\n",
    "    x=\"Location\",\n",
    "    y=\"Revenue\",\n",
    "    hue=\"Platform\",\n",
    "    palette=platform_colors,\n",
    "    ax=axs[0]\n",
    ")\n",
    "axs[0].set_title(\"Revenue Across Platforms by Location\")\n",
    "axs[0].set_xlabel(\"Location\")\n",
    "axs[0].set_ylabel(\"Revenue\")\n",
    "axs[0].grid(True, axis=\"y\", alpha=0.3)\n",
    "axs[0].legend(title=\"Platform\", bbox_to_anchor=(1.02, 1), loc=\"upper left\")\n",
    "\n",
    "pie_colors = [\"#4C72B0\", \"#DD8452\", \"#55A868\"]\n",
    "\n",
    "axs[1].pie(\n",
    "    platform_share[\"Revenue\"],\n",
    "    labels=platform_share[\"Platform\"],\n",
    "    autopct=\"%1.1f%%\",\n",
    "    startangle=90,\n",
    "    wedgeprops=dict(width=0.4),\n",
    "    colors=pie_colors\n",
    ")\n",
    "axs[1].set_title(\"Platform Share of Total Revenue\")\n",
    "\n",
    "plt.tight_layout()\n",
    "st.pyplot(fig)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "39c20216-b281-4d8b-8a04-22dd15c9f836",
   "metadata": {},
   "source": [
    "From the pie chart, most of the customers of supplement products prefer to buy on iHerb. However, according to the bar chart, the customers from Canada prefer to buy on iHerb, meanwhile, customers from the UK prefer to buy on Walmart, and customers from the USA prefer to buy on Amazon. "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "6533ca7e-fccc-48d9-8033-ff1082f68f8c",
   "metadata": {},
   "source": [
    "**4. Track product quality and operational risk by isolating products or regions with unusually high return rates.**"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 39,
   "id": "33f5584d-8a85-4190-8901-5c9f3b578c17",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-06-06 16:18:02.389 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:18:03.037 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:18:03.038 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-06-06 16:18:03.039 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 39,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "fig, axs = plt.subplots(1, 2, figsize=(18, 6))\n",
    "\n",
    "return_product_sorted = return_product.sort_values(\"Average_Return_Rate\", ascending=False).copy()\n",
    "\n",
    "sns.barplot(\n",
    "    data=return_product_sorted.head(10),\n",
    "    y=\"Product Name\",\n",
    "    x=\"Average_Return_Rate\",\n",
    "    ax=axs[0],\n",
    "    color=\"#4C72B0\"\n",
    ")\n",
    "axs[0].set_title(\"Top 10 Products by Average Return Rate\")\n",
    "axs[0].set_xlabel(\"Average Return Rate\")\n",
    "axs[0].set_ylabel(\"Product\")\n",
    "axs[0].grid(True, axis=\"x\", alpha=0.3)\n",
    "\n",
    "return_location_summary = (\n",
    "    df.groupby(\"Location\", as_index=False)\n",
    "      .agg(Average_Return_Rate=(\"Return Rate\", \"mean\"))\n",
    "      .sort_values(\"Average_Return_Rate\", ascending=False)\n",
    ")\n",
    "\n",
    "sns.barplot(\n",
    "    data=return_location_summary,\n",
    "    x=\"Location\",\n",
    "    y=\"Average_Return_Rate\",\n",
    "    ax=axs[1],\n",
    "    color=\"#DD8452\"\n",
    ")\n",
    "axs[1].set_title(\"Average Return Rate by Location\")\n",
    "axs[1].set_xlabel(\"Location\")\n",
    "axs[1].set_ylabel(\"Average Return Rate\")\n",
    "axs[1].grid(True, axis=\"y\", alpha=0.3)\n",
    "\n",
    "plt.tight_layout()\n",
    "st.pyplot(fig)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "0ed02919-4d28-4645-99c0-b3b3d427fea2",
   "metadata": {},
   "source": [
    "-> Track Product Quality\n",
    "The horizontal bar graph shows the top 10 supplement products by average return rate. It shows that Vitamin C has the highest average return rate, while Creatine has the lowest return rate. As a result, Vitamin C products have low quality compared to other supplement products. \n",
    "\n",
    "-> Regions with High Return Rate\n",
    "The vertical bar graph shows that the average return rate at three location where is in the UK, USA, and Canada. it shows that the highest average return rate is in the UK meanwhile the lowest average return rate is in Canada."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "97071443-e84a-4508-867e-6104379a13d5",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
