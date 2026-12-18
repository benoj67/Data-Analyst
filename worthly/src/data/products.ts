
import {
  Laptop,
  Smartphone,
  type LucideIcon,
} from 'lucide-react'

export type Product = {
  name: string
  category: string
  price: string
  previousPrice: string
  savings: string
  retailer: string
  icon: LucideIcon
  description: string
  dealLabel: string
  dealScore: number
  historicalAverage: string
  allTimeLow: string
  history: number[]
}

export const products: Product[] = [
  {
    name: 'Apple MacBook Air 13-inch',
    category: 'Laptops',
    price: '$1,299.00',
    previousPrice: '$1,499.00',
    savings: '13%',
    retailer: 'Example retailer',
    icon: Laptop,
    description: 'Lightweight laptop for everyday productivity.',
    dealLabel: 'Potential deal',
    dealScore: 82,
    historicalAverage: '$1,399.00',
    allTimeLow: '$1,199.00',
    history: [90, 85, 95, 75, 80, 65, 70, 55],
  },
  {
    name: 'Samsung Galaxy S26',
    category: 'Smartphones',
    price: '$1,099.00',
    previousPrice: '$1,199.00',
    savings: '8%',
    retailer: 'Example retailer',
    icon: Smartphone,
    description: 'Premium smartphone with advanced features.',
    dealLabel: 'Price drop',
    dealScore: 68,
    historicalAverage: '$1,149.00',
    allTimeLow: '$999.00',
    history: [75, 80, 70, 85, 65, 70, 60, 55],
  },
  {
    name: 'Gaming laptop',
    category: 'Computers',
    price: '$1,499.00',
    previousPrice: '$1,599.00',
    savings: '6%',
    retailer: 'Example retailer',
    icon: Laptop,
    description: 'Performance-focused gaming laptop.',
    dealLabel: 'Potential deal',
    dealScore: 55,
    historicalAverage: '$1,549.00',
    allTimeLow: '$1,399.00',
    history: [85, 80, 90, 75, 80, 70, 75, 65],
  },
]
