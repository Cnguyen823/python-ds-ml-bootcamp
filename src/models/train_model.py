from sklearn.ensemble import RandomForestClassifier
from joblib import dump

def train_and_save(X, y, out_path='models/rf.joblib'):
    model = RandomForestClassifier()
    model.fit(X, y)
    dump(model, out_path)
    return out_path
