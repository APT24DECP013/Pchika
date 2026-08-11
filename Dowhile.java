import java.util.Scanner; 
class Dowhile { 
public static void main(String[] args) { 
Scanner sc = new Scanner(System.in); 
int number; 
int sum = 0; 
System.out.println("Enter numbers to calculate sum"); 
System.out.println("Enter a negative number to stop"); 
while (true) { 
 
System.out.println("Enter number: "); 
number = sc.nextInt(); 
if (number < 0) { 
System.out.println("Negative number entered. Exing loop."); 
break;  
} 
sum = sum + number; 
} 
System.out.println("-----------------------"); 
System.out.println("Sum of entered numbers: " + sum); 
sc.close(); 
} 
}