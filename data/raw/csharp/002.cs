using System;
public sealed class Basket{public decimal Total{get;private set;}public void Add(decimal price,int count){if(price<0||count<=0)throw new ArgumentOutOfRangeException();Total+=price*count;}}
