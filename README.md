# Customer Retention Prediction

A transparent retention score. Days since the last order, a single order, and a complaint each add risk. The evaluation reports accuracy against always guessing the majority.

Score which customers look likely to stop buying, then compare that score with a majority-class baseline.

## Features

- More than 90 quiet days adds two points. More than 30 adds one.
- One order or fewer adds one point. A complaint adds one.
- Three or more points is high risk.
- The suite accuracy has to beat the majority baseline on the sample.

## Quick start

```bash
python customer_retention_prediction.py
python test_customer_retention_prediction.py
```

## Example

```python
from customer_retention_prediction import risk, evaluate
print(risk({'days_since':120,'orders':1,'complaints':1})['label'])
```

## How it fits together

High risk means the points crossed 3. It is a queue for a person, not a prediction that the customer is gone. evaluate() scores a labeled sample and the baseline that always predicts the more common outcome.

## Limits

The weights are fixed and the sample is small. Refit them on your own orders before using the score on live customers. Do not email a customer from this label alone.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
