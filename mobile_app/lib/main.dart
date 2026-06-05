import 'package:flutter/material.dart';
import 'screens/property_list_screen.dart';
void main() => runApp(const PropertyRentalApp());
class PropertyRentalApp extends StatelessWidget {
  const PropertyRentalApp({super.key});
  @override
  Widget build(BuildContext context) {
    return MaterialApp(title: 'Property Rental Assistant', debugShowCheckedModeBanner: false, theme: ThemeData(primarySwatch: Colors.blue), home: const PropertyListScreen());
  }
}
