# BQC35 — Binary-label quadratic comparison and the signed reserve it isolates

20 November 2026. Author: `/root/original_law`.
**Exact local comparison and a scoped source diagnostic.**
The unrestricted target remains open.

Inputs: MPS35 `11fb2dd7d49f2de162d22c4d4c37ef58bac5981e`,
GCC35 v2 `180b94743104e3efdf95db3925e538e8b6c79ee4`,
PSG35 `d000eb391a68dcee61451c8b890d65a3ed7a6863`.
This comparison is distinct from LSP's convex penalty on the selected
MEAN label relative to a target.

## 1. Exact binary two-branch calculation

Use an augmented physical label b in [0,1], with positive normal
parameter eta, and a local dual

    Phi(t,p,eta)=max(A(t,p),B(t,p)+eta),
    a=A-B,        Z_0=grad_p A,       Z_1=grad_p B,
    R_0=C-D A,    R_1=C-D B.                           (Q1)

Both genuine branches and their source identities must be legal on the
declared patch. The SAME gauge C is used. Let kappa>0.

Adding kappa b^2/2 to the PRIMAL convexified potential gives the
one-dimensional normal inf-convolution

    Phi_after(eta)=inf_theta[
                    Phi(eta-theta)+theta^2/(2kappa)].  (Q2)

On the transition band a<eta<a+kappa, put r=(eta-a)/kappa. Direct
minimization gives

    Phi_after=A+(eta-a)^2/(2kappa),
    b_after=r,
    Z_after=(1-r)Z_0+r Z_1,
    R_after=(1-r)R_0+r R_1.                            (Q3)

Outside the band it equals A on the left and B+eta-kappa/2 on the
right, with the corresponding pure gradients and sources.

On a graph whose actual obstacle labels are exactly zero or one,
b^2=b. Adding the SAME quadratic BEFORE convexifying is therefore
just an affine label shift:

    Phi_before=max(A,B+eta-kappa/2).                   (Q4)

This statement requires that all used modified-obstacle contacts stay
in the declared binary graph. It does not discard gray original
receivers or assert binary localization for an arbitrary modification.

The primal difference is exactly kappa b(1-b)/2 on the common
augmented convex hull. The dual difference on the band is

    Phi_after-Phi_before
       =(kappa/2) min(r^2,(1-r)^2),                    (Q5)

so its maximum is kappa/8. The after-convexification operation fills a
physical segment; the before operation keeps the two true endpoints.

## 2. The exact source moment, including its gauge

At fixed (t,p), integrate over the WHOLE transition band. The total
source masses of the two operations agree. Their first label-weighted
source moments differ by

    integral_[a,a+kappa] [
          R_after b_after-R_before b_before]deta
                            =(kappa/6)(R_0-R_1).       (Q6)

Indeed the after moment is
kappa(R_0/6+R_1/3), whereas the before moment is kappa R_1/2.
The common C cancels from Q6. Thus the comparison isolates the real
signed contact transfer; it does not estimate it.

For any smooth H with H(0)=H(1)=0,

    integral_[a,a+kappa] R_before H(b_before)deta=0,
    integral_[a,a+kappa] R_after H(b_after)deta
       =kappa integral_0^1[(1-r)R_0+rR_1]H(r)dr.        (Q7)

This entropy moment does contain the constant gauge contribution.
An O(kappa) mixed-label source mass becomes an O(1) label-face
matrix after the rank-one identity divides by kappa. Smallness of
the former without an extra factor cannot erase the latter.

Smooth normal/time cutoffs have their real additional edge terms.
Equations Q6--Q7 are the exact local algebra, not a claim that a
moving feature band has no boundary current.

## 3. What the full original plateau birth actually pays

Let ell=g_0(W) be PSG's actual plateau field, and let i=ell(source)
be exactly zero or one. Set p(b)=b^2/2. At every original receiver,

    Delta[p(ell)-ell/2]
                      =-ell_receiver(1-ell_receiver)/2. (Q8)

The source value and all material derivatives of this expression
vanish. PSG's full-tail plateau estimate therefore gives

    |L_k[p(ell)-ell/2]|
                  <=C alpha B_alpha,                  (Q9)

with the SAME original row and all receiving velocities. In the
D+L supersolution convention this correction is nonpositive;
in the Y-L convention its sign is reversed accordingly. Multiplying
by kappa costs at most C kappa alpha B_alpha.

Thus the original composition comparison can be afforded when
kappa alpha is small. It controls the actual original feature work.
It does not identify the source reserve at one true contact with
the reserve at the other contact, or move an original receiver to
the interpolated physical point in Q3.

## 4. Why local birth and complementarity alone do not bound Q6

There is a simple local source diagnostic even when the complementary
sum is constant. Choose two disjoint spatial source patches and, on
them respectively, put

    W_alpha=alpha f_0(t,v),
    W_alpha=1-alpha f_1(t,v),                            (Q10)

where f_i are positive bounded classical solutions of the SAME
constant-row velocity heat equation Y f_i=L f_i on a fixed time strip.
For example use positive constants minus small exponentially decaying
cosine modes. Choose their mode amplitudes or frequencies so that
Y f_0 and Y f_1 differ at the named velocity.

Every original velocity receiver at a source in either patch remains
in that same spatial patch. The original source of W_alpha is exactly
zero there, with the full stable tail. The union field is

    F_alpha=W_alpha(1-W_alpha)/alpha
                         =f_i-alpha f_i^2,             (Q11)

and its full original birth is

    B_alpha=alpha Gamma_k(f_i) ->0.                     (Q12)

Nevertheless YF_alpha tends to Yf_i, and the two values can have an
order-one difference. Thus a bound for a difference of local union
reserves by only the two local births is not an algebraic consequence
of the original equation and complementarity.

One can smoothly glue the two spatial patches to obtain a bounded
classical field, but the intervening normalized source is then unpaid.
No complete native sharp-failure pair or full canonical-contact
construction is asserted by this diagnostic. It does not refute the
target or a comparison using the missing global original equation.

A closing estimate must therefore use additional global native
contact/receiving structure, or control the signed transfer by another
faithful common current. Q6 identifies precisely the quantity that
such an estimate would need to handle.
