import pymongo, tornado, asyncio, json, bson
from pymongo import AsyncMongoClient


#creo un database publisherdb con 2 collector
client = AsyncMongoClient("localhost", 27017)
db = client["publisher_db"]
publishers_collection = db["publishers"]
books_collection = db["books"]
async def initialize():
    #cancello tutto e ripopolo il database
    await books_collection.delete_many({})
    await publishers_collection.delete_many({})

    await books_collection.insert_many(
       [
           {
               "title": "Il barone rampante",
               "author": "Italo Calvino",
               "genre": "Romanzo",
               "year": 1957,
               "publisher_id": "OBJECT_ID_EINAUDI"
           },
           {
               "title": "Se una notte d'inverno un viaggiatore",
               "author": "Italo Calvino",
               "genre": "Romanzo",
               "year": 1979,
               "publisher_id": "OBJECT_ID_EINAUDI"
           },
           {
               "title": "Il nome della rosa",
               "author": "Umberto Eco",
               "genre": "Giallo",
               "year": 1980,
               "publisher_id": "OBJECT_ID_EINAUDI"
           },
           {
               "title": "Il codice da Vinci",
               "author": "Dan Brown",
               "genre": "Giallo",
               "year": 2003,
               "publisher_id": "OBJECT_ID_PENGUIN"
           },
           {
               "title": "Harry Potter e la pietra filosofale",
               "author": "J.K. Rowling",
               "genre": "Fantasy",
               "year": 1997,
               "publisher_id": "OBJECT_ID_PENGUIN"
           },
           {
               "title": "Il signore degli anelli",
               "author": "J.R.R. Tolkien",
               "genre": "Fantasy",
               "year": 1954,
               "publisher_id": "OBJECT_ID_PENGUIN"
           },
           {
               "title": "1984",
               "author": "George Orwell",
               "genre": "Romanzo",
               "year": 1949,
               "publisher_id": "OBJECT_ID_MONDADORI"
           },
           {
               "title": "Hunger Games",
               "author": "Suzanne Collins",
               "genre": "Fantasy",
               "year": 2008,
               "publisher_id": "OBJECT_ID_MONDADORI"
           },
           {
               "title": "La ragazza del treno",
               "author": "Paula Hawkins",
               "genre": "Giallo",
               "year": 2015,
               "publisher_id": "OBJECT_ID_MONDADORI"
           },
           {
               "title": "Harry Potter e il prigioniero di Azkaban",
               "author": "J.K. Rowling",
               "genre": "Fantasy",
               "year": 1999,
               "publisher_id": "OBJECT_ID_HARPERCOLLINS"
           },
           {
               "title": "Il piccolo principe",
               "author": "Antoine de Saint-Exupéry",
               "genre": "Romanzo",
               "year": 1943,
               "publisher_id": "OBJECT_ID_HARPERCOLLINS"
           },
           {
               "title": "Il vecchio e il mare",
               "author": "Ernest Hemingway",
               "genre": "Romanzo",
               "year": 1952,
               "publisher_id": "OBJECT_ID_HARPERCOLLINS"
           },
           {
               "title": "Sostiene Pereira",
               "author": "Antonio Tabucchi",
               "genre": "Romanzo",
               "year": 1994,
               "publisher_id": "OBJECT_ID_FELTRINELLI"
           },
           {
               "title": "La ragazza del treno",
               "author": "Paula Hawkins",
               "genre": "Giallo",
               "year": 2015,
               "publisher_id": "OBJECT_ID_FELTRINELLI"
           },
           {
               "title": "Cecità",
               "author": "José Saramago",
               "genre": "Romanzo",
               "year": 1995,
               "publisher_id": "OBJECT_ID_FELTRINELLI"
           }
       ]
   )



    await publishers_collection.insert_many([
       {
           "name": "Einaudi",
           "founded_year": 1933,
           "country": "Italia"
       },
       {
           "name": "Penguin Random House",
           "founded_year": 2013,
           "country": "USA"
       },
       {
           "name": "Mondadori",
           "founded_year": 1907,
           "country": "Italia"
       },
       {
           "name": "HarperCollins",
           "founded_year": 1989,
           "country": "USA"
       },
       {
           "name": "Feltrinelli",
           "founded_year": 1954,
           "country": "Italia"
       }
   ])

def serialize_document(doc):
    if not doc:
        return None
    doc = dict(doc)
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    if "publisher_id" in doc:
        doc["publisher_id"] = str(doc["publisher_id"])
    return doc

class PublishersHandler(tornado.web.RequestHandler):
    async def get(self):
        #due possibili filtri
        name=self.get_argument("name",None)
        country=self.get_argument("country",None)

        query={}
        if name:
            query["name"]=name
        
        if country:
            query["country"]=country

        risultato=await publishers_collection.find(query) # nel caso in cui la query sia vuota legge tutti gli elementi che ci sono in publishers_collection

        risultato=[serialize_document(r) for r in risultato]

        self.write({"publishers": risultato}) #dare una risposta


    async def post(self):
        data=json.loads(self.request.body.decode()) #carico il body come dizionario
        await publishers_collection.insert_one(data)
        #controllare errori

        

class PublisherHandler(tornado.web.RequestHandler):
  async def get(self): #leggo i dati dalla query string
      name=self.get_argument("name", None)
      anno=self.get_argument("founded_year", None)
      paese=self.get_argument("country",None)


      editore={"name":name, "anno":anno,"country":paese}
     
      dict={}
      publisher=publishers.find()
      async for pb in publisher:
          pb["_id"]=str(pb["_id"])
         
         


  async def post(self):
      ris=await db.insert_one({"name":"Gigi","founded_year":1900, "country":"Venezuela"})
      print(ris.inserted_id)




  async def put(self):
      res=await db.update({"name":"Gigi"},{"$set":{"founded year":1800}}, {"country":"Venezuela"})
      print(res)




  async def delete(self):
      res=await db.delete_one({"name":"Gigi"})
      print(res.deleted_count)




class BooksHandler(tornado.web.RequestHandler):
  def get(self):
      pass


  def post(self):
      pass




  def put(self):
      pass




  def delete(self):
      pass




class BookHandler(tornado.web.RequestHandler):
  def GET(self):
      pass

async def main(shutdown_event):
   app = make_app()
   app.listen(8888) #facciamo partire l'applicazione in ascolto sulla porta 8888
   print("Server in ascolto su http://localhost:8888/publishers") 
   await shutdown_event.wait() #attendo ctrl c 


def make_app():
    #ritorniamo l'applicazione completa
    return tornado.web.Application([
        (r"/publishers", PublishersHandler),
        (r"/publishers/([a-zA-Z0-9]{24})", PublisherHandler),
        (r"/publishers/([a-zA-Z0-9]{24})/books", BooksHandler),
        (r"/publishers/([a-zA-Z0-9]{24})/books/([a-zA-Z0-9]{24})", BookHandler),
    ])


if __name__=='__main__':
  asyncio.run(initialize())
  shutdown_event = asyncio.Event()
  try:
      asyncio.run(main(shutdown_event))
  except KeyboardInterrupt:
      shutdown_event.set()
      print("spento tutto")
