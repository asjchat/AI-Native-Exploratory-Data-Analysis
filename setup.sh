#!/bin/bash
# Setup script for EDA Skill

echo "🔧 Setting up Exploratory Data Analysis Skill..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not found"
    exit 1
fi

echo "✓ Python 3 found"

# Check/install required packages
echo "📦 Checking required packages..."

packages=("pandas" "numpy" "matplotlib" "seaborn" "scipy")

for package in "${packages[@]}"; do
    if python3 -c "import $package" 2>/dev/null; then
        echo "  ✓ $package"
    else
        echo "  ⚠ $package not found, installing..."
        pip3 install $package --quiet
    fi
done

# Make scripts executable
echo "🔑 Making scripts executable..."
chmod +x scripts/*.py

# Test data profiler
echo "🧪 Testing data profiler..."
if python3 scripts/data_profiler.py test-cases/sample_ecommerce_data.csv --output /tmp/test_profile.json > /dev/null 2>&1; then
    echo "  ✓ Data profiler working"
    rm -f /tmp/test_profile.json
else
    echo "  ⚠ Data profiler test failed"
fi

# Generate sample data if not exists
if [ ! -f "test-cases/sample_ecommerce_data.csv" ]; then
    echo "📊 Generating sample dataset..."
    python3 test-cases/generate_sample_data.py
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Install the skill: claude skills install $(pwd)"
echo "2. Test with: Upload test-cases/sample_ecommerce_data.csv"
echo "3. Say: 'Analyze this data'"
echo ""
echo "See README.md for full documentation"
