import pandas as pd
def get_data(path:str,**kwrags)-> pd.DataFrame:
    try:
        data = pd.read_csv(path)
        print("file loaded successfully")
        print(data.shape)
    except FileNotFoundError:
        print("file not found")
        data = pd.DataFrame()
    return(data)
    
if __name__=='__main__':
    data = get_data('data.csv')


