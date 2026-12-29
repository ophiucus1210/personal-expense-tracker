import pytest 
from exp_tracker import cal_total
from exp_tracker import update_category_total
from exp_tracker import normalize_category
from exp_tracker import validate_amount
from exp_tracker import validate_expense_count
from exp_tracker import normalize_description
from exp_tracker import calculate_statistics
def test_cal_total():
  assert cal_total(0,500)==500
def test_decimal_values():
  assert cal_total(100.50,49.50)==150
def test_zero_amount():
  assert cal_total(500,0)==500
def test_large_values():
  assert cal_total(1000000,2000000)==3000000
def test_float_precision():
  assert cal_total(0.1,0.2)==pytest.approx(0.3)
def test_cat_total():
  cat_totals={}
  update_category_total(cat_totals,"food",100)
  assert cat_totals=={"food":100}
def test_existing_category():
  cat_totals={"food":200}
  update_category_total(cat_totals,"food",100)
  assert cat_totals=={"food":300}
def test_new_category():
  cat_totals={"food":200}
  update_category_total(cat_totals,"travel",500)
  assert cat_totals=={"food":200,"travel":500}
def test_other_category_unaffected():
  cat_totals={"food":200,"travel":500}
  update_category_total(cat_totals,"travel",200)
  assert cat_totals=={"food":200,"travel":700}
def test_uppercase_category():
  categ="FOOD"
  assert normalize_category(categ)=="food"
def test_category_whitespace():
  categ="  food "
  assert normalize_category(categ)=="food"
def test_combined_normalization():
  categ=" FoOd"
  assert normalize_category(categ)=="food"
def test_valid_amount():
  amount="500"
  assert validate_amount(amount)==True
def test_decimal_amount():
  amount="100.50"
  assert validate_amount(amount)==True
def test_zero_invalid_amount():
  amount="0"
  assert validate_amount(amount)==False
def test_negative_amount():
  amount="-100"
  assert validate_amount(amount)==False
def test_non_numeric_amount():
  amount="hello"
  assert validate_amount(amount)==False
def test_nan_amount():
  amount="nan"
  assert validate_amount(amount)==False
def test_infinite_amount():
  amount="inf"
  assert validate_amount(amount)==False
def test_validate_expense_count():
  n="5"
  assert validate_expense_count(n)==True
def test_zero_expense_count():
  n="0"
  assert validate_expense_count(n)==True
def test_negative_expense_count():
  n="-3"
  assert validate_expense_count(n)==False
def test_decimal_expense_count():
  n="1.00"
  assert validate_expense_count(n)==False
def test_normal_description():
  desc="Lunch with friends"
  assert normalize_description(desc)=="Lunch with friends"
def test_empty_description():
  desc=""
  assert normalize_description(desc)=="No description"
def test_whitespace_description():
  desc="  "
  assert normalize_description(desc)=="No description"
def test_normal_statistics():
  amounts=[100,200,300]
  result=calculate_statistics(amounts)
  assert result==[200,200,300,100]
def test_single_statistics():
  amounts=[500]
  result=calculate_statistics(amounts)
  assert result==[500,500,500,500]
def test_outlier_statistics():
  amounts=[100,150,200,250,5000]
  result=calculate_statistics(amounts)
  assert result==[1140,200,5000,100]
def test_empty_statistics():
  amounts=[]
  result=calculate_statistics(amounts)
  assert result==None