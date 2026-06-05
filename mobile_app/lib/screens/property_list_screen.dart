import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';
import '../models/property.dart';
import '../services/api_service.dart';
class PropertyListScreen extends StatefulWidget { const PropertyListScreen({super.key}); @override State<PropertyListScreen> createState() => _PropertyListScreenState(); }
class _PropertyListScreenState extends State<PropertyListScreen> {
  final ApiService apiService = ApiService(); late Future<List<Property>> properties;
  @override void initState() { super.initState(); properties = apiService.fetchProperties(); }
  Future<void> openOriginalWebsite(String url) async { await launchUrl(Uri.parse(url), mode: LaunchMode.externalApplication); }
  @override Widget build(BuildContext context) {
    return Scaffold(appBar: AppBar(title: const Text('Regina Rentals')), body: FutureBuilder<List<Property>>(future: properties, builder: (context, snapshot) {
      if (snapshot.hasData) { final listings = snapshot.data!; return ListView.builder(itemCount: listings.length, itemBuilder: (context, index) { final p = listings[index]; return Card(margin: const EdgeInsets.all(12), child: Padding(padding: const EdgeInsets.all(14), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text(p.title, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold)), const SizedBox(height: 6), Text('\$${p.rentPrice}/month'), Text('${p.location} • ${p.bedrooms} bed • ${p.bathrooms} bath'), Text('Company: ${p.companyName}'), Text('Pets: ${p.petPolicy}'), const SizedBox(height: 10), ElevatedButton(onPressed: () => openOriginalWebsite(p.sourceUrl), child: const Text('Contact / Book Viewing'))]))); }); }
      if (snapshot.hasError) return Center(child: Text('Error: ${snapshot.error}'));
      return const Center(child: CircularProgressIndicator());
    }));
  }
}
