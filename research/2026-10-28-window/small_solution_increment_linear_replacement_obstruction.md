# Small solution increments and jump energy do not pay a linear replacement

Date: 2026-10-28. Construction suggested by `/root`; explicit reconstruction
and parameter audit by `/root/mixed_current`.
Status: exact pointwise operator diagnostic. It is not an actual-law
counterexample with small integrated source, and not a counterexample
to the classical Holder target.

The proposed comparison would retain the original coefficient only
where a solution increment is appreciable, replacing it by a simple
reference on the small-increment set. The following example shows that
near-zero solution values, arbitrarily small individual increments,
a small full jump energy, evenness, and zero original operator at the
base point do not themselves bound the replacement's linear residual.

## SIR1. A bounded smooth two-frequency profile

Work in one velocity dimension. Fix 0<sigma<2 and strict ellipticity
contrast 0<lambda<Lambda. Put a0=(lambda+Lambda)/2 and
m=(Lambda-lambda)/2. For c>0 define

    D_c(y)=cos(y)-1-c(cos(2y)-1),
    A_sigma=int (1-cos(y)) |y|^(-1-sigma)dy > 0.

All integrals below converge: D_c=O(y^2) near zero and is bounded at
infinity. A change of scale gives

    M_c=int D_c(y)|y|^(-1-sigma)dy
        =A_sigma(c*2^sigma-1).

Let c*=2^(-sigma). Since sigma<2, c*>1/4. At every c>1/4,
D_c is positive near zero, because its quadratic coefficient is
2c-1/2, while D_c(pi)=-2. Thus

    Q_c=int |D_c(y)| |y|^(-1-sigma)dy > 0.

Choose c>c* sufficiently close to c* that

    0 < a0 M_c/Q_c <= m/2.

This is possible by dominated continuity and Q_(c*)>0. The resulting
c is fixed in terms of the structural parameters. Set C0=2+c and

    g_(epsilon,r)(v)
        =epsilon [C0+cos(v/r)-c cos(2v/r)].

Then epsilon<=g<=C_g epsilon, where C_g=3+2c, and g(0)=3epsilon.
For epsilon<=1/C_g this is a smooth [0,1]-valued near-zero profile,
and every first or centered second increment is bounded by C epsilon.

## SIR2. Original cancellation and a large reference residual

Let b_c=-a0 M_c/Q_c, and choose the original even multiplier

    k_(epsilon,r)(w)=a0+b_c sign(D_c(w/r)).

The value of sign at zero is immaterial. This coefficient lies strictly
inside [lambda,Lambda]. With the usual centered stable generator,

    L_k g(0)
       =epsilon r^(-sigma) [a0 M_c+b_c Q_c] = 0.       (SIR2.1)

The constant reference a0 gives instead

    L_(a0)g(0)=a0 M_c epsilon r^(-sigma)>0.            (SIR2.2)

Thus the nonzero replacement residual is not an original source term
at this point. It results entirely from changing the multiplier.

The full original jump energy at the same point is

    Gamma_k g(0)=Q2 epsilon^2 r^(-sigma),              (SIR2.3)
    Q2=int D_c(y)^2 [a0+b_c sign D_c(y)]
                                      |y|^(-1-sigma)dy.

The structural constant Q2 is finite and strictly positive. Therefore

    |(L_(a0)-L_k)g(0)| / Gamma_k g(0)
                         =a0 M_c/(Q2 epsilon).        (SIR2.4)

There is no bound for this ratio as the solution values and increments
become small. Evenness does not remove the defect: D_c is already the
centered second difference, and both its signs are essential to the
original cancellation.

For a prescribed small energy alpha, take

    r^sigma=Q2 epsilon^2/alpha.

Then Gamma_k g(0)=alpha, whereas the residual is
(a0 M_c/Q2) alpha/epsilon. For example epsilon=alpha^2 gives
g(0)=3alpha^2, all receiving values O(alpha^2), full jump energy alpha,
zero original generator, and a replacement residual of order 1/alpha.
The associated r tends to zero like alpha^(3/sigma).

This example is also compatible with a harmless small-exponent modulus:
for every exponent beta in (0,1],

    |g(v)-g(v')| <= C epsilon r^(-beta) |v-v'|^beta.

With beta=alpha and epsilon=alpha^2, this seminorm tends to zero.
Thus merely adding the sharp-profile upper Holder bound does not repair
the local algebra. The example does not supply the two separated
near-binary branches or the global equation needed by the target.

## SIR3. Consequence for a small-increment switch

If the proposed switch retains the original k only where
|g(w)-g(0)| exceeds a threshold tau>=C epsilon, it retains no marks
at this base point. The modified coefficient is exactly the reference,
and SIR2.2 is the resulting error. The same applies to a switch using
the centered second increment. Thus the assertion that the retained
coefficient has a finite solution-weighted entropy cost is not enough:
one must separately pay the linear generator residual on the discarded
small-increment set.

Cauchy--Schwarz with the full energy would require an integral of the
coefficient difference squared against the unweighted Levy measure,
which is infinite here. A bound against the weaker critical logarithmic
measure does not supply that missing factor. Near-binary smallness
does not change this infinite-mass issue.

## SIR4. What the actual time/source hypothesis might still add

The example is intentionally pointwise. It does NOT show that an actual
law can spend a fixed macroscopic time at these bases while retaining
E TV(B)<=C alpha. On its natural fast scale t~r^sigma, the linear
residual integrated over time has size O(epsilon), and the jump energy
has size O(epsilon^2). The fast pointwise blowup can therefore be
amortized by a sufficiently short residence time.

Consequently this construction blocks a local implication from small
increments and energy to a small replacement residual. It leaves open
whether the actual near-binary law, its small total source variation,
and a suitable occupation estimate could pay the residual AFTER time
integration. Such an estimate would need to use that additional actual
dynamic information; it cannot be obtained by the discarded-mark
pointwise Cauchy--Schwarz step or by assuming that a switched law
inherits the original source and bracket budgets.
