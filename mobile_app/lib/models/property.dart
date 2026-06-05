class Property {
  final int id;
  final String title, companyName, location, address, parking, petPolicy, amenities, description, imageUrl, sourceUrl, availability;
  final int rentPrice, bedrooms, bathrooms;
  Property({required this.id, required this.title, required this.companyName, required this.location, required this.address, required this.rentPrice, required this.bedrooms, required this.bathrooms, required this.parking, required this.petPolicy, required this.amenities, required this.description, required this.imageUrl, required this.sourceUrl, required this.availability});
  factory Property.fromJson(Map<String, dynamic> json) => Property(
    id: json['id'] ?? 0,
    title: json['title'] ?? '',
    companyName: json['company_name'] ?? '',
    location: json['location'] ?? '',
    address: json['address'] ?? '',
    rentPrice: json['rent_price'] ?? 0,
    bedrooms: json['bedrooms'] ?? 0,
    bathrooms: json['bathrooms'] ?? 0,
    parking: json['parking'] ?? '',
    petPolicy: json['pet_policy'] ?? '',
    amenities: json['amenities'] ?? '',
    description: json['description'] ?? '',
    imageUrl: json['image_url'] ?? '',
    sourceUrl: json['source_url'] ?? '',
    availability: json['availability'] ?? '',
  );

  Map<String, dynamic> toJson() => {
    'id': id,
    'title': title,
    'company_name': companyName,
    'location': location,
    'address': address,
    'rent_price': rentPrice,
    'bedrooms': bedrooms,
    'bathrooms': bathrooms,
    'parking': parking,
    'pet_policy': petPolicy,
    'amenities': amenities,
    'description': description,
    'image_url': imageUrl,
    'source_url': sourceUrl,
    'availability': availability,
  };
}
