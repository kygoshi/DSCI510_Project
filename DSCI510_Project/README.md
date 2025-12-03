# Book Data Collection and Analysis Project 

## Project Overview 
This project is a complete data science project. It collects book data from the books.toscrape.com website using web scraping technology, and then performs data cleaning, processing, and visualization analysis. The project is implemented in Python and uses Jupyter Notebook for data analysis and visualization presentation.

## Project Objectives 
1. Collect the book information data from online bookstores.
2. Clean and preprocess the raw data.
3. Conduct exploratory data analysis (EDA).
4. Generate data visualization charts and analysis reports.
5. Explore the relationships among book prices, ratings, categories, etc.

## Project Structure 
```
DSC/
├── data/                          # Data directory
│   ├── raw/                      # Raw data
│   │   └── books_data.csv        # Crawled original book data (1000 entries)
│   └── processed/                # Processed data
│       └── books_data_cleaned.csv # Cleaned book data
├── src/                          # Source code directory
│   ├── get_data.py           # Data collection script
│   ├── clean_data.py         # Data cleaning script
│   └── run_analysis.py       # Data analysis script
├── results/                      # Result output directory
│   ├── final_report.pdf         # Final report (PDF format)
│   ├── get_data.ipynb           # Data collection script
│   ├── clean_data.ipynb         # Data cleaning script
│   └── run_analysis.ipynb       # Data analysis script
├── README.md                     # Project description document
├── requirements.txt              # Project dependencies
└── project_proposal.md           # Project proposal document ```

### Data Field 
| Field Name | Type | Description | |--------|------|------|
| title | Text | Book Title |
| price | Number | Book Price (GBP) |
| rating | Integer | Rating (1-5 stars) |
| rating_text | Text | Rating Text Description |
| availability | Text | Inventory Status |
| detail_url | Text | Book Details Page URL |
| description | Text | Book Description |
| upc | Text | Universal Product Code |
| product_type | Text | Product Type |
| price_excl_tax | Number | Tax Excluded Price |
| price_incl_tax | Number | Tax Included Price |
| tax | Number | Tax Amount |
| stock_quantity | Integer | Inventory Quantity |
| num_reviews | Integer | Number of Reviews |
| category | Text | Book Category |
| price_range | Classification | Price Range (Derived Field) |
| stock_level | Classification | Stock Level (Derived Field) |

1. Data Collection 
Run `src/get_data.ipynb` to collect the book data: 
```bash
jupyter notebook src/get_data.ipynb
```

**Function Description**:
- Scrape the book list page data from books.toscrape.com
- Access the detail page of each book to obtain complete information
- Save the original data to `data/raw/books_data.csv` 
**Collected Content**:
- Basic Information: Title, Price, Rating, Inventory Status
- Detailed Information: Description, UPC, Taxes, Inventory Quantity, Category 
2. Data Cleaning 
Run `src/clean_data.ipynb` to perform data cleaning: 
```bash
jupyter notebook src/clean_data.ipynb
```

**Cleaning Steps**:
- Check for missing values
- Remove spaces before and after titles
- Delete blank records
- Check for duplicate data
- Save the cleaned data to `data/processed/books_data_cleaned.csv` 
3. Data Analysis and Visualization 
Run `src/run_analysis.ipynb` to conduct data analysis: 
```bash
jupyter notebook src/run_analysis.ipynb
```

**Analysis Contents**:
- Price statistics analysis (mean, median, maximum value, minimum value)
- Price distribution histogram
- Price range distribution bar chart
- Rating distribution pie chart
- Scatter plot of price and rating (including trend line)
- Book category distribution pie chart (Top 10) 
## Key Findings 
### Price Analysis
- **Average Price**: £35.07
- **Median Price**: £35.98
- **Price Range**: £10.00 - £59.99
- **Price Distribution**: Exhibits a relatively uniform distribution, concentrated in the range of £20 - £50 
### Rating Analysis
- **Rating Scale**: 1-5 stars
- **Rating Distribution**: The distribution of ratings is relatively balanced across all categories. 
### Classification Analysis
- Covers multiple book categories, including:
- Poetry (Poetry)
- Historical Fiction (Historical Fiction)
- Fiction (Fiction)
- Mystery (Suspense)
- History (History)
- Young Adult (Teenagers)
- Business (Business)
- Music (Music)
- Science Fiction (Science Fiction) Wait

### Relationship between Price and Rating
- Analyze the correlation between price and rating through scatter plots and trend lines
- Provide data support for book purchasing decisions
