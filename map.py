import folium
from IPython.display import display

map_center= [33.6844,73.0479]

mymap=folium.Map(location=map_center, zoom_start =12)

folium.Marker(
    [0,0] ,
    popup= "Islamabad", 
    icon=folium.Icon(color= "green", icon="info-sign")
).add_to(mymap)


mymap.save("mymap.html")
print("Map has been saved to mymap.html")