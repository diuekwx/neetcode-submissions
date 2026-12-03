class DynamicArray {
    public int[] a;
    public int length = 0;
    public DynamicArray(int capacity) {
        a = new int[capacity];

    }

    public int get(int i) {
        return a[i];
    }

    public void set(int i, int n) {
        a[i] = n;
    }

    public void pushback(int n) {
        if (length == a.length){
            resize();
        }
        a[length] = n;
        length++;
    }

    public int popback() {
        if (length > 0) {
            // soft delete the last element
            length--;
        }
        return a[length];
    }

    private void resize() {
       int s  = this.a.length * 2;
        int[] arr = new int[s];
        for (int i =0; i < length; i++){
            arr[i] = a[i];
        }
        a = arr;

    }

    public int getSize() {
        return length;
    }

    public int getCapacity() {
        return a.length;
    }
}
