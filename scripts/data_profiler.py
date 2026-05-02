#!/usr/bin/env python3
"""
Data Profiling Script for EDA Skill

Automated data quality assessment and statistical profiling.
Usage: python data_profiler.py <input_file> [--output report.json]
"""

import pandas as pd
import numpy as np
import json
import sys
from pathlib import Path
from scipy import stats
from typing import Dict, Any, List, Tuple


def load_data(file_path: str) -> pd.DataFrame:
    """Load CSV or Excel file into DataFrame"""
    file_path = Path(file_path)
    
    if file_path.suffix.lower() in ['.csv', '.txt', '.tsv']:
        # Try common delimiters
        for delimiter in [',', '\t', ';', '|']:
            try:
                df = pd.read_csv(file_path, delimiter=delimiter, encoding='utf-8')
                if df.shape[1] > 1:  # Valid if more than 1 column
                    return df
            except:
                continue
        # Fallback
        df = pd.read_csv(file_path, encoding='utf-8', encoding_errors='ignore')
    
    elif file_path.suffix.lower() in ['.xlsx', '.xls']:
        df = pd.read_excel(file_path)
    
    else:
        raise ValueError(f"Unsupported file type: {file_path.suffix}")
    
    return df


def assess_data_quality(df: pd.DataFrame) -> Dict[str, Any]:
    """Comprehensive data quality assessment"""
    
    quality_report = {
        'missing_data': {},
        'duplicates': {},
        'data_types': {},
        'outliers': {},
        'zero_variance': [],
        'high_cardinality': []
    }
    
    # Missing data analysis
    missing_counts = df.isnull().sum()
    missing_pct = (missing_counts / len(df) * 100).round(2)
    quality_report['missing_data'] = {
        col: {'count': int(missing_counts[col]), 'percentage': float(missing_pct[col])}
        for col in df.columns if missing_counts[col] > 0
    }
    
    # Duplicate rows
    duplicate_count = df.duplicated().sum()
    quality_report['duplicates'] = {
        'count': int(duplicate_count),
        'percentage': float(round(duplicate_count / len(df) * 100, 2))
    }
    
    # Data type inconsistencies
    for col in df.columns:
        dtype = str(df[col].dtype)
        quality_report['data_types'][col] = dtype
        
        # Check if numeric column stored as object
        if dtype == 'object':
            try:
                pd.to_numeric(df[col].dropna(), errors='raise')
                quality_report['data_types'][col] = 'object_but_numeric'
            except:
                pass
    
    # Outlier detection (numeric columns only)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        outliers = detect_outliers_iqr(df[col].dropna())
        if len(outliers) > 0:
            quality_report['outliers'][col] = {
                'count': len(outliers),
                'percentage': float(round(len(outliers) / len(df) * 100, 2)),
                'extreme_values': outliers[:5].tolist()  # Show top 5
            }
    
    # Zero variance columns
    for col in df.columns:
        if df[col].nunique() == 1:
            quality_report['zero_variance'].append(col)
    
    # High cardinality categoricals (potential IDs)
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    for col in categorical_cols:
        unique_ratio = df[col].nunique() / len(df)
        if unique_ratio > 0.95:  # >95% unique values
            quality_report['high_cardinality'].append({
                'column': col,
                'unique_count': int(df[col].nunique()),
                'unique_ratio': float(round(unique_ratio, 3))
            })
    
    return quality_report


def detect_outliers_iqr(series: pd.Series, threshold: float = 1.5) -> np.ndarray:
    """Detect outliers using IQR method"""
    Q1 = series.quantile(0.25)
    Q3 = series.quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - threshold * IQR
    upper_bound = Q3 + threshold * IQR
    
    outliers = series[(series < lower_bound) | (series > upper_bound)]
    return outliers.values


def statistical_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """Generate statistical summaries for all columns"""
    
    summary = {
        'numeric': {},
        'categorical': {},
        'temporal': {}
    }
    
    # Numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        series = df[col].dropna()
        
        summary['numeric'][col] = {
            'count': int(len(series)),
            'mean': float(series.mean()),
            'median': float(series.median()),
            'std': float(series.std()),
            'min': float(series.min()),
            'max': float(series.max()),
            'skewness': float(series.skew()),
            'kurtosis': float(series.kurtosis()),
            'percentiles': {
                '25%': float(series.quantile(0.25)),
                '75%': float(series.quantile(0.75)),
                '95%': float(series.quantile(0.95))
            }
        }
    
    # Categorical columns
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    for col in categorical_cols:
        series = df[col].dropna()
        value_counts = series.value_counts()
        
        summary['categorical'][col] = {
            'count': int(len(series)),
            'unique': int(series.nunique()),
            'mode': str(series.mode()[0]) if len(series.mode()) > 0 else None,
            'top_values': {
                str(k): int(v) for k, v in value_counts.head(10).items()
            }
        }
    
    # Temporal columns (detect datetime)
    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            series = df[col].dropna()
            summary['temporal'][col] = {
                'count': int(len(series)),
                'min_date': str(series.min()),
                'max_date': str(series.max()),
                'date_range_days': int((series.max() - series.min()).days)
            }
    
    return summary


def generate_profile_report(df: pd.DataFrame) -> Dict[str, Any]:
    """Generate complete data profile"""
    
    report = {
        'overview': {
            'n_rows': int(len(df)),
            'n_columns': int(len(df.columns)),
            'memory_mb': float(round(df.memory_usage(deep=True).sum() / 1024**2, 2)),
            'columns': df.columns.tolist()
        },
        'quality': assess_data_quality(df),
        'statistics': statistical_summary(df)
    }
    
    return report


def main():
    if len(sys.argv) < 2:
        print("Usage: python data_profiler.py <input_file> [--output report.json]")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = 'profile_report.json'
    
    if '--output' in sys.argv:
        output_idx = sys.argv.index('--output')
        if len(sys.argv) > output_idx + 1:
            output_file = sys.argv[output_idx + 1]
    
    print(f"Loading data from {input_file}...")
    df = load_data(input_file)
    
    print(f"Profiling {len(df)} rows × {len(df.columns)} columns...")
    report = generate_profile_report(df)
    
    print(f"Saving report to {output_file}...")
    with open(output_file, 'w') as f:
        json.dump(report, f, indent=2)
    
    print("✓ Profile complete!")
    print(f"\nQuick Stats:")
    print(f"  Rows: {report['overview']['n_rows']:,}")
    print(f"  Columns: {report['overview']['n_columns']}")
    print(f"  Missing data columns: {len(report['quality']['missing_data'])}")
    print(f"  Duplicate rows: {report['quality']['duplicates']['count']:,}")


if __name__ == '__main__':
    main()
