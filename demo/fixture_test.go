//go:build orderdemo

package demo

import "testing"

// Deliberate isolation bug: one test leaves the shared cart non-empty.
var cartItems int

func TestAddItem(t *testing.T) {
	cartItems++
	if cartItems != 1 {
		t.Fatal("unexpected item count")
	}
}

func TestEmptyCart(t *testing.T) {
	if cartItems != 0 {
		t.Fatal("new cart should be empty")
	}
}

func TestSubtotal(t *testing.T) {
	if 2*500 != 1000 {
		t.Fatal("wrong subtotal")
	}
}
