import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/property.dart';
class ApiService {
  static const String baseUrl = 'http://10.0.2.2:5000';
  Future<List<Property>> fetchProperties() async {
    final response = await http.get(Uri.parse('$baseUrl/api/properties'));
    if (response.statusCode == 200) {
      final List data = jsonDecode(response.body);
      return data.map((item) => Property.fromJson(item)).toList();
    }
    throw Exception('Failed to load properties');
  }

  Future<Property> createProperty(Property p) async {
    final response = await http.post(Uri.parse('$baseUrl/api/properties'), headers: {'Content-Type': 'application/json'}, body: jsonEncode(p.toJson()));
    if (response.statusCode == 201 || response.statusCode == 200) {
      return Property.fromJson(jsonDecode(response.body));
    }
    throw Exception('Failed to create property');
  }

  Future<Property> updateProperty(int id, Property p) async {
    final response = await http.put(Uri.parse('$baseUrl/api/properties/$id'), headers: {'Content-Type': 'application/json'}, body: jsonEncode(p.toJson()));
    if (response.statusCode == 200) {
      return Property.fromJson(jsonDecode(response.body));
    }
    throw Exception('Failed to update property');
  }

  Future<void> deleteProperty(int id) async {
    final response = await http.delete(Uri.parse('$baseUrl/api/properties/$id'));
    if (response.statusCode == 204 || response.statusCode == 200) return;
    throw Exception('Failed to delete property');
  }
}
