# FLM35 — Fixed-target mixing can survive vanishing phase variance

20 November 2026. Author: `/root/original_law`.
**Exact finite variational diagnostic; independent audit requested.**
This is not an original kinetic PDE example or a target counterexample.

The calculation tests the proposed parameter window
`a^(sigma/2)<<kappa<<a`: a large local phase curvature a might force
contact atoms toward an original center, while a smaller label penalty
could pay their reselection. The native logarithmic height/separation
relation leaves a precise obstruction to that inference.

Exact current interfaces: ASL35
`7136458b370f85662e77fcf0d62fdeb4aedbc09a`, JMR35 v2
`631e8d6e33868325e2956ddf919b298034d8af0b`, and the earlier local
binary comparison BQC35
`8ce52318eba43bca00aac8c00686c34a65daa734`.

## F1. The shifted fixed-target value has a useful true upper bound

For an original nonnegative height F and label `0<=ell<=1`, take the
single target `h=1/2`. In the unregularized phase-mean formulation set

    K(z)=inf_(E_mu A=z) {
          E_mu F + E_mu q-q(z)
                    +(kappa/2)(E_mu ell-1/2)^2},
    K_tilde=K-kappa/8.                                  (F1)

Writing `b=E_mu ell`, this is exactly

    K_tilde=inf_(E_mu A=z) {
          E_mu F+J_q(mu)-(kappa/2)b(1-b)}.                (F2)

The mean-label penalty has not become a positive variance penalty.
Its shifted form rewards mixed mean labels. Nevertheless the literal
point-atom competitor at EVERY center and receiver gives

    K_tilde(z)<=F(z)-(kappa/2)ell(z)(1-ell(z))<=F(z).     (F3)

Thus the common endpoint constant does cancel from the LARGE receiving
upper bound; a fictitious `kappa/8` per receiving mark is unnecessary.
For JMR's phase Moreau variant, the same bound has the explicit additional
`Cr` from `q-q^r`.

The global lower bound supplied by nonnegativity of F and convexity of q
is only `K_tilde>=-kappa/8`. Without a better lower bound, an absolute
second-difference estimate must retain this possible negative part.
The nonnegative unshifted K has source height of order kappa and hence
the generic negative-curvature bound scales like

    a^(sigma/2) kappa^(1-sigma/2).                      (F4)

Dividing F4 by kappa does not tend to zero when `a/kappa` grows.
Using a height-independent `a^(sigma/2)` price therefore requires an
additional lower-height argument for the shifted value on the ACTUAL
source/receiver carrier. The algebraic subtraction alone does not give it.

## F2. An exact three-atom model

Use one phase coordinate x, with all other coordinates fixed. Permit
the three genuine points

    x_0=0,       x_-=-delta,       x_+=delta,
    ell(x_0)=0,  ell(x_-)=ell(x_+)=1,
    F(x_0)=0,    F(x_-)=F(x_+)=H>=0,
    q(x)=a x^2/2,       a>0.                             (F5)

The center is zero. The mean constraint forces the two opposite-point
weights to be equal. Write their total weight as beta in `[0,1]`; the
source weight is `1-beta`. Every admissible probability is then

    mu_beta=(1-beta)delta_0
                    +(beta/2)(delta_(-delta)+delta_delta).

Its shifted cost is exactly

    C(beta)=beta[H+a delta^2/2-kappa/2]
                                      +(kappa/2)beta^2. (F6)

Put `E_delta=H+a delta^2/2`. Since E_delta is nonnegative, the unique
minimizing mean label is

    beta_*=(1/2-E_delta/kappa)_+.                        (F7)

If this is positive, the minimum value equals

    C(beta_*)=-(kappa/2)beta_*^2<0.                     (F8)

The original center has height ZERO and label zero. Its point-atom
shifted cost is zero. The negative mixed value is a genuine improvement
inside this finite variational problem, with no arbitrary selector.

## F3. The logarithmic native separation permits this configuration

Impose the cross-colour height/distance relation

    H=c log(1/delta),       c>0,
    0<delta<=1.                                         (F9)

This has exactly the logarithmic scale furnished by the native sharp
modulus when one source has bounded own height. It is a lower separation
certificate, not an original source equation.

For `a>=c`, minimizing E_delta over delta in `(0,1]` gives

    delta=sqrt(c/a),
    E_delta=(c/2)log(a/c)+c/2.                           (F10)

Now choose ANY power `0<theta<1` and `kappa=a^theta`. Then

    beta_* ->1/2,
    E_(mu_beta*) |A-0|^2=beta_* c/a ->0,
    E_(mu_beta*) F=beta_* (c/2)log(a/c) ->infinity.      (F11)

Thus the individual atoms approach the actual center, their total
phase variance vanishes, and the unique mean label still tends to one
half rather than to the actual label zero. The logarithmically growing
contact heights are permitted by the point-competitor budget of order
kappa.

In particular choose `sigma/2<theta<1`, which is possible for EVERY
`0<sigma<2`. The entire proposed window

    a^(sigma/2)<<kappa<<a

holds, while label fidelity fails in F11. Consequently that window and
the native logarithmic separation, by themselves, cannot identify
individual phase proximity with colour fidelity.

One may also fit the finite native modulus at these three points.
For a spatial separation delta and native exponent alpha, take

    W(0)=0,
    W(+delta)=W(-delta)=delta^(alpha/(1+sigma)),
    H_alpha=[1-delta^(alpha/(1+sigma))]/alpha.            (F12)

The displayed same-time sharp modulus between the center and either
other point is saturated. At fixed delta, H_alpha tends to
`log(1/delta)/(1+sigma)` as alpha decreases. If
`alpha log(1/delta)` is small, the two outer points lie in the opposite
plateau. The harmonic-union height at those points differs from H_alpha
by the factor W, which tends to one in this order. These are compatible
THREE-POINT data only. No globally classical original solution or
uniform source certificate is manufactured by F12.

## F4. What would repair the argument

If all opposite-colour contacts were known to have one fixed height
bound H_*, the native separation delta_(H_*) would be fixed. A sufficiently
large `a delta_(H_*)^2/kappa` could then dominate the mixing reward in F2.
But neither `E F<=M+kappa/8` nor phase-variance collapse bounds each
contact height independently of kappa and a. F11 realizes exactly that
missing possibility with heights growing only logarithmically.

Even a weighted bound for F does not automatically suffice unless its
constant is independent of the label penalty and its carrier is the
same actual contact/receiver carrier being used. An original source or
full receiving-birth estimate might exclude this configuration; that
would be additional dynamical information beyond F5--F12.

The next concrete task is therefore to test the original harmonic
union source and its full B_F against precisely these high but
logarithmic, nearby opposite-colour contacts. The present note identifies
the required new payment and preserves the useful all-receiver upper
bound F3. It proves no failure of the target theorem.
