
def loadData(fileUrl):
    try:
        code = ""
        with open(fileUrl , "r" , encoding = "utf-8") as fp:
            code = fp.read()
        return code
    except FileNotFoundError:
        print(f"unable to find the location : {fileUrl}")
    except Exception as e:
        print("unable to load file",e)



def fetchMovieData(soup,code):

    try:
        result = []

        header = ["Movie Name" , "Year" , "Duration" , "Rating" , "Likes"]
        result.append(header)
        
        movieList = soup.find('ul' , {'class':"ipc-metadata-list ipc-metadata-list--dividers-between sc-d24d5d37-0 hDHQeM detailed-list-view ipc-metadata-list--base"})
        movies = movieList.find_all('li')

        count = 1
        
        for item in movies:

            if(count==250):
                break
            
            movie = []
            movieData = item.find('div',{'class':"sc-b4f120f6-0 bQhtuJ"})

            nameDiv = movieData.find('div',{'class':"ipc-title ipc-title--base ipc-title--title ipc-title--title--reduced ipc-title-link-no-icon ipc-title--on-textPrimary sc-87337ed2-2 dRlLYG dli-title with-margin"})
            name = nameDiv.find('h3')
            movie.append(name.text)

            DurationDiv = movieData.find('div',{'class':'sc-b4f120f6-6 kprlzj dli-title-metadata'})
            Duration = DurationDiv.find_all('span')
            try:
                year = Duration[0]
                movie.append(year.text)
            except IndexError:
                movie.append(None)
            try:
                time = Duration[1]
                movie.append(time.text)
            except IndexError:
                movie.append(None) 

            try:
                review =  movieData.find('span',{'class':"ipc-rating-star ipc-rating-star--base ipc-rating-star--imdb ratingGroup--imdb-rating"})
                ratings = review.find_all('span')
                movie.append(ratings[0].text)
                movie.append(ratings[1].text)
            except:
                movie.append(None) 
                movie.append(None)


            count += 1
                
            result.append(movie)
    
        return result
        
    except:
        print("unable to parse source code !! ")


def dumpRawData(data , filePath):
    try:
        with open(filePath , "w" , encoding = "utf-8") as fp:
            for movie in data:
                for elem in range(len(movie)-1):
                    item = movie[elem]
                    fp.write(str(item))
                    fp.write(str(","))
                item = movie[-1]
                fp.write(str(item))
                fp.write("\n")
            
    except FileNotFoundError:
        print(f"Unable to identify the file location {filePath} !!")
    except:
        print("an Error Occur during writing data into file")
        
    