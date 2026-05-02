#!/usr/bin/env python3
"""
HTML Report Generator for EDA Skill

Generates interactive HTML reports with visualizations and findings.
Usage: python generate_report.py --profile profile.json --output report.html
"""

import json
import sys
from pathlib import Path
from typing import Dict, Any, List
import base64
from io import BytesIO


def load_profile(profile_path: str) -> Dict[str, Any]:
    """Load profile JSON"""
    with open(profile_path, 'r') as f:
        return json.load(f)


def generate_html_report(
    profile: Dict[str, Any],
    findings: Dict[str, Any],
    context: Dict[str, Any],
    viz_paths: List[str] = None
) -> str:
    """Generate complete HTML report"""
    
    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>EDA Report - {context.get('domain', 'Dataset Analysis')}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f5f5;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 40px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 15px;
            margin-bottom: 30px;
        }}
        
        h2 {{
            color: #34495e;
            margin-top: 40px;
            margin-bottom: 20px;
            padding-left: 10px;
            border-left: 4px solid #3498db;
        }}
        
        h3 {{
            color: #7f8c8d;
            margin-top: 25px;
            margin-bottom: 15px;
        }}
        
        .metadata {{
            background: #ecf0f1;
            padding: 20px;
            border-radius: 5px;
            margin-bottom: 30px;
        }}
        
        .metadata-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
        }}
        
        .metadata-item {{
            background: white;
            padding: 15px;
            border-radius: 5px;
        }}
        
        .metadata-label {{
            font-size: 0.85em;
            color: #7f8c8d;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        .metadata-value {{
            font-size: 1.5em;
            font-weight: bold;
            color: #2c3e50;
            margin-top: 5px;
        }}
        
        .alert {{
            padding: 15px;
            border-radius: 5px;
            margin: 15px 0;
        }}
        
        .alert-warning {{
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            color: #856404;
        }}
        
        .alert-info {{
            background: #d1ecf1;
            border-left: 4px solid #17a2b8;
            color: #0c5460;
        }}
        
        .alert-success {{
            background: #d4edda;
            border-left: 4px solid #28a745;
            color: #155724;
        }}
        
        .finding {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 5px;
            margin: 15px 0;
            border-left: 4px solid #6c757d;
        }}
        
        .finding-title {{
            font-weight: bold;
            font-size: 1.1em;
            margin-bottom: 10px;
            color: #495057;
        }}
        
        .finding-evidence {{
            margin-top: 10px;
            padding-left: 20px;
            border-left: 2px solid #dee2e6;
            color: #6c757d;
        }}
        
        .confidence {{
            display: inline-block;
            padding: 3px 10px;
            border-radius: 3px;
            font-size: 0.85em;
            font-weight: bold;
        }}
        
        .confidence-high {{
            background: #d4edda;
            color: #155724;
        }}
        
        .confidence-medium {{
            background: #fff3cd;
            color: #856404;
        }}
        
        .confidence-low {{
            background: #f8d7da;
            color: #721c24;
        }}
        
        .next-step {{
            background: white;
            border: 2px solid #3498db;
            padding: 20px;
            border-radius: 5px;
            margin: 15px 0;
        }}
        
        .next-step-priority {{
            display: inline-block;
            padding: 5px 12px;
            border-radius: 3px;
            font-size: 0.9em;
            font-weight: bold;
            margin-bottom: 10px;
        }}
        
        .priority-high {{
            background: #dc3545;
            color: white;
        }}
        
        .priority-medium {{
            background: #ffc107;
            color: #333;
        }}
        
        .priority-low {{
            background: #28a745;
            color: white;
        }}
        
        .visualization {{
            margin: 30px 0;
            text-align: center;
        }}
        
        .visualization img {{
            max-width: 100%;
            height: auto;
            border-radius: 5px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .toc {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 5px;
            margin-bottom: 30px;
        }}
        
        .toc ul {{
            list-style: none;
            padding-left: 20px;
        }}
        
        .toc li {{
            margin: 8px 0;
        }}
        
        .toc a {{
            color: #3498db;
            text-decoration: none;
        }}
        
        .toc a:hover {{
            text-decoration: underline;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #dee2e6;
        }}
        
        th {{
            background: #f8f9fa;
            font-weight: bold;
            color: #495057;
        }}
        
        tr:hover {{
            background: #f8f9fa;
        }}
        
        .stat-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin: 20px 0;
        }}
        
        .stat-card {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            text-align: center;
        }}
        
        .stat-value {{
            font-size: 2em;
            font-weight: bold;
            color: #3498db;
        }}
        
        .stat-label {{
            font-size: 0.9em;
            color: #6c757d;
            margin-top: 5px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 Exploratory Data Analysis Report</h1>
        
        <div class="metadata">
            <div class="metadata-grid">
                <div class="metadata-item">
                    <div class="metadata-label">Domain</div>
                    <div class="metadata-value">{context.get('domain', 'N/A')}</div>
                </div>
                <div class="metadata-item">
                    <div class="metadata-label">Rows</div>
                    <div class="metadata-value">{profile['overview']['n_rows']:,}</div>
                </div>
                <div class="metadata-item">
                    <div class="metadata-label">Columns</div>
                    <div class="metadata-value">{profile['overview']['n_columns']}</div>
                </div>
                <div class="metadata-item">
                    <div class="metadata-label">Memory</div>
                    <div class="metadata-value">{profile['overview']['memory_mb']:.1f} MB</div>
                </div>
            </div>
        </div>
        
        <div class="toc">
            <h3>📑 Table of Contents</h3>
            <ul>
                <li><a href="#executive-summary">Executive Summary</a></li>
                <li><a href="#data-quality">Data Quality Assessment</a></li>
                <li><a href="#key-findings">Key Findings</a></li>
                <li><a href="#limitations">Limitations & Caveats</a></li>
                <li><a href="#next-steps">Recommended Next Steps</a></li>
            </ul>
        </div>
        
        <h2 id="executive-summary">🎯 Executive Summary</h2>
        <div class="alert alert-info">
            {generate_executive_summary(findings)}
        </div>
        
        <h2 id="data-quality">🔍 Data Quality Assessment</h2>
        {generate_quality_section(profile['quality'])}
        
        <h2 id="key-findings">💡 Key Findings</h2>
        {generate_findings_section(findings)}
        
        <h2 id="limitations">⚠️ Limitations & Caveats</h2>
        {generate_limitations_section(findings.get('limitations', []))}
        
        <h2 id="next-steps">🚀 Recommended Next Steps</h2>
        {generate_next_steps_section(findings.get('next_steps', []))}
        
    </div>
</body>
</html>
"""
    
    return html


def generate_executive_summary(findings: Dict[str, Any]) -> str:
    """Generate executive summary HTML"""
    summary_points = findings.get('executive_summary', [])
    
    if not summary_points:
        return "<p>No summary available.</p>"
    
    html = "<ul style='padding-left: 20px;'>"
    for point in summary_points:
        html += f"<li style='margin: 10px 0;'>{point}</li>"
    html += "</ul>"
    
    return html


def generate_quality_section(quality: Dict[str, Any]) -> str:
    """Generate data quality section HTML"""
    html = ""
    
    # Missing data
    if quality.get('missing_data'):
        html += "<h3>Missing Data</h3>"
        html += "<table><tr><th>Column</th><th>Missing Count</th><th>Percentage</th></tr>"
        for col, stats in quality['missing_data'].items():
            html += f"<tr><td>{col}</td><td>{stats['count']:,}</td><td>{stats['percentage']:.1f}%</td></tr>"
        html += "</table>"
    else:
        html += "<div class='alert alert-success'>✓ No missing data detected</div>"
    
    # Duplicates
    if quality['duplicates']['count'] > 0:
        html += f"<div class='alert alert-warning'>⚠️ Found {quality['duplicates']['count']:,} duplicate rows ({quality['duplicates']['percentage']:.1f}%)</div>"
    
    # Outliers
    if quality.get('outliers'):
        html += "<h3>Outliers Detected</h3>"
        html += "<table><tr><th>Column</th><th>Outlier Count</th><th>Percentage</th></tr>"
        for col, stats in quality['outliers'].items():
            html += f"<tr><td>{col}</td><td>{stats['count']}</td><td>{stats['percentage']:.1f}%</td></tr>"
        html += "</table>"
    
    return html


def generate_findings_section(findings: Dict[str, Any]) -> str:
    """Generate findings section HTML"""
    html = ""
    
    categories = ['confirming', 'contradicting', 'unexpected']
    titles = {
        'confirming': '✓ Confirming Evidence',
        'contradicting': '✗ Contradicting Evidence',
        'unexpected': '💫 Unexpected Patterns'
    }
    
    for category in categories:
        category_findings = findings.get(category, [])
        if category_findings:
            html += f"<h3>{titles[category]}</h3>"
            for finding in category_findings:
                confidence_class = f"confidence-{finding.get('confidence', 'medium').lower()}"
                html += f"""
                <div class="finding">
                    <div class="finding-title">
                        {finding['insight']}
                        <span class="confidence {confidence_class}">{finding.get('confidence', 'Medium')} Confidence</span>
                    </div>
                    <div class="finding-evidence">
                        <strong>Evidence:</strong> {finding.get('evidence', 'N/A')}
                    </div>
                    {f"<div class='finding-evidence'><strong>Caveat:</strong> {finding['caveat']}</div>" if finding.get('caveat') else ''}
                </div>
                """
    
    return html


def generate_limitations_section(limitations: List[str]) -> str:
    """Generate limitations section HTML"""
    if not limitations:
        return "<p>No specific limitations identified.</p>"
    
    html = "<ul style='padding-left: 20px;'>"
    for limitation in limitations:
        html += f"<li style='margin: 10px 0;'>{limitation}</li>"
    html += "</ul>"
    
    return html


def generate_next_steps_section(next_steps: List[Dict[str, Any]]) -> str:
    """Generate next steps section HTML"""
    if not next_steps:
        return "<p>No recommendations at this time.</p>"
    
    html = ""
    for i, step in enumerate(next_steps, 1):
        priority = step.get('priority', 'medium').lower()
        priority_class = f"priority-{priority}"
        
        html += f"""
        <div class="next-step">
            <span class="next-step-priority {priority_class}">{step.get('priority', 'Medium').upper()} PRIORITY</span>
            <h4>{i}. {step['action']}</h4>
            <p><strong>Why it matters:</strong> {step.get('rationale', 'N/A')}</p>
            <p><strong>Effort:</strong> {step.get('effort', 'N/A')}</p>
        </div>
        """
    
    return html


def main():
    # Simple command-line interface
    # In practice, this would be called programmatically from the main skill
    print("HTML Report Generator")
    print("This script is designed to be called programmatically.")
    print("Use: python generate_report.py --profile profile.json --output report.html")


if __name__ == '__main__':
    main()
