class Univariate():
#Method-1
    def QuanQual1(dataset):
        quan = list(dataset.select_dtypes(include=['int64','float64']).columns)
        qual = list(dataset.select_dtypes(include=['object']).columns)

        return quan,qual
# Method-2    
    def QuanQual2(dataset):
        quan = []
        qual = []
        for columnName in dataset.columns:
            # print(columnName)
            if(dataset[columnName].dtype == 'O'):
                # print("qual")
                qual.append(columnName)
            else:
                # print("quan")
                quan.append(columnName)
        return quan, qual