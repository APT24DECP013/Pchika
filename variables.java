public class variables {
	int a=10;
	static int b=20;
	void display()
	{
		int c=30;
		System.out.println("local variables:"+c);
		System.out.println("instance variables:"+a);
		System.out.println("static variables:"+b);
	}
	public static void main(String[] args)
	{
		variables obj1=new variables();
		obj1.display();
		System.out.println("chaithra kalpana");
		variables obj2=new variables();
		obj2.a=50;
		obj2.display();
	}
}
		