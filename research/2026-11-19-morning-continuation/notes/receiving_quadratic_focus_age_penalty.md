# Quadratic age penalties: valid focus geometry and the mixed zero-age term

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **QFA32**, version 1.
Status: geometric lemma and corrected normalization boundary. No complete
sharp-family realization or target theorem is claimed.

Use the complete FAN32 source
`receiving_future_focus_normalization_ledger.md`, blob
`d35eba7d6717aad0fd4777f29a44164e2650a58b`, and its fixed hypotheses
FAN1. The proposed replacement below was suggested by root. Root,
receiving, and alternative each checked the zero-age boundary separately.

## 1. The age bound survives the quadratic replacement

Keep k=1+sigma, N=8, D=D_(A,tau), a=tau/D^sigma and the fractions
p,q from FAN2. Take alpha/k<beta<alpha/sigma and beta<1. Replace the
linear penalty by

    Psi(a)=(1+(a/epsilon)^2)^(beta/2),
    F_2(xi,zeta,tau)=D^alpha Psi(tau/D^sigma).          (QFA1)

This is kinetically homogeneous of degree alpha. FAN4 now reads

    |Delta f|/F_2
       <=M [1+C A^(-alpha)+C a^(alpha/k)]
                     /(1+(a/epsilon)^2)^(beta/2).     (QFA2)

The quotient is uniformly bounded as a tends to infinity because
beta>alpha/k. Its supremum is still at least the actual velocity
seminorm M, using velocity-only pairs with tau=0.

For r=alpha/k and x>=1,

    [(1+x^2)^(beta/2)-1]/x^r>=2^(beta/2)-1.           (QFA3)

To check monotonicity set X=x^2 and apply the elementary derivative
calculation of FAN7 with exponents beta/2 and r/2. Therefore the strict
condition

    C A^(-alpha)+C epsilon^(alpha/k)<2^(beta/2)-1       (QFA4)

forces a<epsilon for every pair/age whose quotient is at least M.
One may also require A^k epsilon<=1, or any smaller fixed bound.

## 2. A genuinely positive selected focus has the favorable sign

Suppose a selected pair is normalized by D=1 and has age a_0>0.
Assume separately that the sharp modulus defined by the same global
F_2 supremum has been realized on the later physical strip. Keep the
focus fixed and set tau(t)=a_0-t for 0<=t<=a_0. The focused d is
constant under relative free transport. Its normalized barrier is

    B=d^alpha [1+tau(t)^2/(epsilon^2 d^(2sigma))]^(beta/2)
                       /(1+(a_0/epsilon)^2)^(beta/2).

Then exactly

    T B=-beta tau B/(epsilon^2 d^(2sigma)+tau^2)<=0.   (QFA5)

The radial logarithmic derivative is

    alpha-sigma beta x^2/(1+x^2)>0,
                 x=tau/(epsilon d^sigma).           (QFA6)

Hence the same fixed inner radial flattening as FAN preserves the
majorant and the material sign. On tau<=epsilon and A^k epsilon<=1,
its velocity derivatives and full stable receiving action are O(alpha),
with the declared structural flattening and beta/alpha fixed. The full
tail still requires alpha<sigma. These are conditional positive-age
source properties; they do not produce a positive lower age bound.

## 3. The exact zero-age focus-shift expansion

At a normalized zero-age pair D_0(xi,zeta)=1, shifting the focus to h>0
changes BOTH the spatial shear and the age penalty. If xi!=0, direct
differentiation gives

    F_2'(0)/alpha
       =(A^N/k)|xi|^(N/k-2)(xi.zeta)
       =(A^k/k) q^(N-k)|zeta| cos(angle(xi,zeta)).     (QFA7)

The quadratic age penalty contributes no linear term. The shear term
QFA7 is still present. At a minimum of the denominator over tau>=0,
the boundary condition at tau=0 permits this derivative to be positive;
it does not force it to vanish. The existing small-q estimate alone
does not make QFA7 structural: its available A exponent is the same
positive exponent identified in FAN11.

Thus a general zero-age focus shift has

    [F_2(h)-F_2(0)]/(alpha h)
           ->(A^N/k)|xi|^(N/k-2)(xi.zeta).             (QFA8)

Dividing a native entrance correction by a genuine receipt mass
proportional to h retains that constant. It cannot be replaced by
an o(1) term merely because the age penalty is quadratic.

For an EXACT same-position pair xi=0, |zeta|=1, the useful repair is
valid:

    F_2(h)-1
       =(beta/2)h^2/epsilon^2
          +(alpha/N)A^N h^(N/k)+o(h^2+h^(N/k)).        (QFA9)

Here all parameters are fixed and N/k>2. The normalized entrance
correction divided by h tends to zero. The same o(h) conclusion holds
for a fixed nonzero xi orthogonal to zeta, since the linear term is
zero and D is smooth there. It also holds along a sequence of genuinely
interior positive-age minimizers approaching zero, if the corresponding
normalized phase parameters converge: their stationarity condition
forces the limiting term QFA7 to vanish. It does NOT cover an arbitrary
boundary maximizer or a merely near-maximizing positive-age sequence.

## 4. Exact remaining normalization obligation

The corrected quadratic penalty proves QFA3--6 and removes the old
linear AGE-PENALTY debit in the same-position or orthogonal zero-age
case. It does not remove the mixed shear debit QFA7. A full use needs
one of the following established facts: a genuine positive selected
age with a usable strip; a zero-age selected pair with the required
vanishing shear derivative; or a same-law payment of the retained
mixed entrance term. None is inferred from FAN's coarse comparison
alone. The original unrestricted target remains open.
