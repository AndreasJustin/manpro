import pandas as pd
import numpy as np

def categorize_product(description):
    """
    Intelligently categorize products based on description keywords.
    
    Args:
        description (str): Product description
        
    Returns:
        str: Product category
    """
    # Handle missing descriptions
    if pd.isna(description) or description == 'No description available':
        return 'Uncategorized'
    
    # Convert to uppercase for case-insensitive matching
    desc = str(description).upper()
    
    # Define category rules (order matters - more specific first)
    
    # Lighting & Candles
    if any(word in desc for word in ['LIGHT', 'CANDLE', 'LAMP', 'LANTERN', 'T-LIGHT', 'TEALIGHT']):
        return 'Lighting & Candles'
    
    # Kitchenware & Dining
    if any(word in desc for word in ['CUP', 'MUG', 'PLATE', 'BOWL', 'SPOON', 'FORK', 'KNIFE', 
                                      'TEAPOT', 'COFFEE', 'TEA', 'KITCHEN', 'DINNER', 'LUNCH',
                                      'BREAKFAST', 'CAKE', 'SUGAR', 'SALT', 'PEPPER']):
        return 'Kitchenware & Dining'
    
    # Bags & Storage
    if any(word in desc for word in ['BAG', 'TOTE', 'STORAGE', 'BOX', 'BASKET', 'CONTAINER',
                                      'HOLDER', 'CASE', 'POUCH', 'SUITCASE', 'LUNCH BOX']):
        return 'Bags & Storage'
    
    # Home Decor & Ornaments
    if any(word in desc for word in ['ORNAMENT', 'DECORATION', 'DECOR', 'WALL', 'HANGING',
                                      'PICTURE', 'FRAME', 'MIRROR', 'CLOCK', 'VASE',
                                      'PLAQUE', 'SIGN', 'BUNTING', 'GARLAND', 'WREATH']):
        return 'Home Decor & Ornaments'
    
    # Gifts & Seasonal
    if any(word in desc for word in ['HEART', 'LOVE', 'VALENTINE', 'CHRISTMAS', 'XMAS',
                                      'BIRTHDAY', 'GIFT', 'PRESENT', 'CELEBRATION',
                                      'PARTY', 'WEDDING', 'EASTER', 'HALLOWEEN']):
        return 'Gifts & Seasonal'
    
    # Stationery & Cards
    if any(word in desc for word in ['CARD', 'NOTEBOOK', 'PEN', 'PENCIL', 'PAPER', 'STATIONERY',
                                      'ENVELOPE', 'WRITING', 'NOTE', 'MEMO', 'DIARY']):
        return 'Stationery & Cards'
    
    # Toys & Games
    if any(word in desc for word in ['TOY', 'GAME', 'PUZZLE', 'DOLL', 'TEDDY', 'BEAR',
                                      'GLIDER', 'BALL', 'PLAY', 'CHILDREN', 'KIDS']):
        return 'Toys & Games'
    
    # Garden & Outdoor
    if any(word in desc for word in ['GARDEN', 'PLANT', 'FLOWER', 'OUTDOOR', 'BIRD',
                                      'SEED', 'POT', 'GARDENING', 'WATERING']):
        return 'Garden & Outdoor'
    
    # Textiles & Fabrics
    if any(word in desc for word in ['FABRIC', 'TOWEL', 'CUSHION', 'PILLOW', 'BLANKET',
                                      'NAPKIN', 'TABLECLOTH', 'APRON', 'CLOTH', 'COTTON']):
        return 'Textiles & Fabrics'
    
    # Fashion & Accessories
    if any(word in desc for word in ['FASHION', 'JEWELRY', 'JEWELLERY', 'NECKLACE', 'BRACELET',
                                      'EARRING', 'RING', 'WATCH', 'SCARF', 'HAT', 'GLOVE']):
        return 'Fashion & Accessories'
    
    # Bathroom & Personal Care
    if any(word in desc for word in ['BATHROOM', 'SOAP', 'WASH', 'SHOWER', 'BATH', 'TOILETRY',
                                      'COSMETIC', 'BEAUTY', 'HYGIENE']):
        return 'Bathroom & Personal Care'
    
    # Office & Business
    if any(word in desc for word in ['OFFICE', 'DESK', 'FILE', 'FOLDER', 'ORGANIZER',
                                      'BUSINESS', 'PROFESSIONAL', 'DOCUMENT']):
        return 'Office & Business'
    
    # Food & Beverages
    if any(word in desc for word in ['FOOD', 'DRINK', 'CHOCOLATE', 'COOKIE', 'BISCUIT',
                                      'SWEET', 'SNACK', 'JAM', 'SAUCE', 'WINE', 'BEER']):
        return 'Food & Beverages'
    
    # Art & Craft
    if any(word in desc for word in ['PAINT', 'BRUSH', 'CRAFT', 'ART', 'DRAW', 'COLOUR',
                                      'COLOR', 'CREATIVE', 'MAKE', 'DIY']):
        return 'Art & Craft'
    
    # Books & Media
    if any(word in desc for word in ['BOOK', 'MAGAZINE', 'CD', 'DVD', 'MUSIC', 'MEDIA',
                                      'READING', 'LITERATURE']):
        return 'Books & Media'
    
    # Vintage & Collectibles
    if any(word in desc for word in ['VINTAGE', 'RETRO', 'ANTIQUE', 'CLASSIC', 'NOSTALGIC',
                                      'COLLECTION', 'RARE', 'LIMITED']):
        return 'Vintage & Collectibles'
    
    # Default category
    return 'Other Products'

def clean_data(input_file, output_file):
    """
    Reads data from a CSV file, performs data cleaning, and saves the cleaned data to a new CSV file.

    Args:
        input_file (str): The path to the input CSV file.
        output_file (str): The path to save the cleaned CSV file.
    """
    # Read the dataset
    print(f"Reading data from {input_file}...")
    df = pd.read_csv(input_file, encoding='latin1')
    print("Initial data shape:", df.shape)
    print("Initial missing values:")
    print(df.isnull().sum())

    # --- Data Cleaning Steps ---

    # 1. Remove special stock codes
    special_codes = ['POST', 'M', 'C2', 'BANK CHARGES', 'PADS', 'DOT', 'AMAZONFEE']
    df = df[~df['StockCode'].astype(str).isin(special_codes)]
    print(f"\nData shape after removing special stock codes: {df.shape}")

    # 2. Remove cancelled invoices (InvoiceNo starts with 'C')
    df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
    print(f"Data shape after removing cancelled invoices: {df.shape}")

    # 3. Drop rows with missing CustomerID
    df.dropna(axis=0, subset=['CustomerID'], inplace=True)
    print("\nData shape after dropping rows with missing CustomerID:", df.shape)

    # 4. Convert CustomerID to integer
    df['CustomerID'] = df['CustomerID'].astype(int)

    # 5. Handle missing Description
    df['Description'].fillna('No description available', inplace=True)

    # 6. Remove rows with non-positive Quantity and UnitPrice
    df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
    print("Data shape after removing non-positive Quantity and UnitPrice:", df.shape)

    # 7. Remove outliers from Quantity and UnitPrice using the IQR method
    for col in ['Quantity', 'UnitPrice']:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        initial_shape = df.shape
        df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
        print(f"Data shape after removing outliers from {col}: {df.shape} (removed {initial_shape[0] - df.shape[0]} rows)")

    # 8. Convert InvoiceDate to datetime objects
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # 9. Remove duplicate rows
    df.drop_duplicates(inplace=True)
    print("Data shape after dropping duplicates:", df.shape)

    # 10. Add Product Category column (intelligent categorization)
    print("\nAdding Product Category column...")
    df['ProductCategory'] = df['Description'].apply(categorize_product)
    
    # Display category distribution
    print("\nProduct Category Distribution:")
    print(df['ProductCategory'].value_counts())
    print(f"\nTotal categories: {df['ProductCategory'].nunique()}")

    # --- End of Cleaning ---

    # Display info of the cleaned dataframe
    print("\nCleaned data info:")
    df.info()
    print("\nCleaned data missing values:")
    print(df.isnull().sum())
    print("\nCleaned data shape:", df.shape)

    # Save the cleaned dataframe to a new CSV file
    print(f"\nSaving cleaned data to {output_file}...")
    df.to_csv(output_file, index=False)
    print("Data cleaning complete.")

if __name__ == '__main__':
    import os
    
    # Define the input and output file paths (relative to project root)
    # Get the project root directory (parent of scripts/)
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    input_csv = os.path.join(project_root, 'online_retail.csv')
    output_csv = os.path.join(project_root, 'online_retail_cleaned.csv')
    
    # Run the data cleaning process
    clean_data(input_csv, output_csv)
