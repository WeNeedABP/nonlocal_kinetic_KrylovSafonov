# Periodic velocity barriers and a projected lattice-fan budget

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Complete auxiliary candidate, author checked; not a full projected occupation
theorem.** Unlike `finite_variation_annular_obstruction_20261025.md`, every
estimate here uses the full two-sided stable bounds. A periodic power barrier
avoids summing a separate velocity-slab estimate for every lattice point. It
then controls occupation of a specific family of moving spatial strips. In
particular it excludes the exact quantization geometry in that weaker-class
counterexample.

## PVB1. Scope and periodic velocity occupation

Work in d=1, `0<sigma<2`, and fixed `0<lambda<=Lambda`. Let an existing actual
kinetic process satisfy `dX=Vdt` and have an increment-even pure-jump velocity
compensator K obeying

    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma)

up to a stopping time tau<=T. The coefficients may depend predictably on the
whole past. The symmetric compensated drift is zero, and no continuous
martingale component is present. The actual finite-perturbation processes in
CB7 are included; existence of an arbitrary rough limiting process is not
asserted. Initial states may be arbitrary.

There is an exponent `kappa in (0,sigma)`, depending only on the displayed
parameters, such that for every lattice spacing l>0 and `0<r<=l/8`,

    E int_0^tau 1_{dist(V_t,lZ)<r}dt
       <=C (r/l)^kappa (T+l^sigma).                    (PVB1.1)

The bound has no factor counting the lattice points in a velocity box.

### Complete periodic-barrier construction

VS1 in `velocity_slab.md`, frozen blob
`3f65b913c359299715b94c7002dc9d2f8d9a5619`, supplies
`p in [sigma/2,sigma)`, `kappa=sigma-p>0`, and c>0, such that

    L_K (rho^2+y^2)^(p/2) >= c(rho+|y|)^(-kappa).      (PVB1.2)

This is a pointwise generator inequality for every even kernel in the full
class. Its proof uses the positive tail near exponent sigma and the stable
upper bound on the negative second difference. No regularity in the base
point is involved.

For `0<rho<=1/32`, form a smooth 1-periodic function psi_rho on the unit cell
`[-1/2,1/2]`. It equals `(rho^2+y^2)^(p/2)` for `|y|<=1/8`, equals1 for
`|y|>=1/4`, and is joined with one fixed smooth cutoff. Its values are uniformly
bounded, and its first two derivatives are uniformly bounded on every fixed
neighborhood avoiding the integer lattice. Then, for all y,

    L_K psi_rho(y)
       >=c(rho+dist(y,Z))^(-kappa)-C.                 (PVB1.3)

Here is the tail comparison in detail. At distance <=1/16 from an integer,
translate that integer to zero and subtract the uncapped power in (PVB1.2).
The difference vanishes for `|z|<=1/8`; since the base lies in `|y|<=1/16`,
only increments of magnitude >=1/16 contribute. The difference is bounded by
`C(1+|z|^p)`, whose stable tail is integrable because p<sigma. The resulting
generator error has absolute value <=C. At distance >=1/16 from the lattice,
the periodic profile has uniformly bounded second derivatives on a fixed
neighborhood, and is bounded globally. Splitting the generator at that fixed
radius bounds its absolute value by C; increasing C proves (PVB1.3) there too.

Scale this profile as

    Phi_(r,l)(v)=l^p psi_(r/l)(v/l).

It has oscillation at most C l^p, and (PVB1.3) becomes

    L_K Phi_(r,l)(v)
       >=c(r+dist(v,lZ))^(-kappa)-C l^(-kappa).        (PVB1.4)

The function is bounded and smooth, and its generator is bounded for fixed
r,l. Dynkin's formula up to tau therefore gives

    c E int_0^tau (r+dist(V_t,lZ))^(-kappa)dt
       <=C l^p+C T l^(-kappa).

On the band of width r the integrand is at least `(2r)^(-kappa)`. Multiplying
by r^kappa proves (PVB1.1) when r/l<=1/32. For `1/32<r/l<=1/8`, use the trivial
bound T and enlarge C. Only bounded test functions have been used, so no
velocity-moment assumption or endpoint-overshoot estimate is needed.

## PVB2. A raw occupation bound for a finite lattice of slopes

Fix a slope radius R>=1, `0<k<=1`, spatial period h>0, strip half-width
`0<rho<=h/8`, and time horizon `T<=1`. Define

    E = {(t,x):0<=t<=T, dist(x-jkt,hZ)<rho
                   for some integer j with |jk|<=R}.

For any auxiliary `0<r<=k/16`, the actual stopped occupation satisfies

    E int_0^tau 1_E(t,X_t)dt
    <= C_R [T rho/(hk)
             +(rho/k)(r^(-1)+T r^(-1-sigma))
             +(r/k)^kappa(T+k^sigma)].               (PVB2.1)

The same statement holds after a time translation and after restricting E to
any fixed spatial box.

**Proof.** Choose a smooth h-periodic function b with values in [0,1], equal
to1 on `dist(y,hZ)<rho` and zero on `dist(y,hZ)>2rho`. Its mean m satisfies
`0<=m<=C rho/h`. The mean-zero primitive H of b-m can be chosen periodic with
`||H||_infinity<=C rho`: on a period its total positive derivative is at most
the integral of b, which is <=C rho.

Let chi be a fixed smooth even cutoff, zero on [-1,1] and one off (-2,2), and
set `g_r(z)=chi(z/r)/z`, smoothly zero near zero. Direct second-difference
estimation, as in AP1 of `averaging_probe.md` (blob
`4f11e8a0970433da58810c17ad0a5ed2713cc84f`), gives

    ||g_r||_infinity<=C/r,       |L_K g_r(V-a)|<=C r^(-1-sigma). (PVB2.2)

For one slope a=jk, test with `H(x-at)g_r(v-a)`. Its exact transport derivative
is `(b(x-at)-m)chi((v-a)/r)`, while its collision generator is
`H(x-at)L_K g_r(v-a)`. The stopped Dynkin identity and the bounded endpoints
therefore imply

    E int_0^tau b(X_t-at)chi((V_t-a)/r)dt
       <=C [T rho/h+rho/r+T rho r^(-1-sigma)].        (PVB2.3)

All tests and their transport derivatives are bounded. The same cutoff
argument as AP1 justifies the identity if a compact-test formulation is used;
alternatively the actual semimartingale formula applies directly. No spatial
Jacobian or coefficient differentiation is introduced.

At a point of E, if `dist(V_t,kZ)>=2r`, the cutoff for every listed slope is1.
Hence pointwise

    1_E(t,X_t)
       <=sum_(|jk|<=R) b(X_t-jkt)chi((V_t-jk)/r)
                         +1_{dist(V_t,kZ)<2r}.

There are at most C_R/k slopes. Sum (PVB2.3) and apply (PVB1.1) with lattice
k and band2r. This proves (PVB2.1).

## PVB3. An optimized unit-window bound

With T<=1, the raw bound implies

    E int_0^tau 1_E(t,X_t)dt
       <=C_R [rho/(hk)
          +(rho/k^(2+sigma))^(kappa/(1+sigma+kappa))]. (PVB3.1)

To see this, let `z=rho/k^(2+sigma)`. If z is sufficiently small, choose
`r=k z^(1/(1+sigma+kappa))`, so r<=k/16. The term rho/(kr) is no larger than
rho/(k r^(1+sigma)), because r<=1. Since T+k^sigma<=2, the other two relevant
terms are bounded by

    C [z (r/k)^(-1-sigma)+(r/k)^kappa],

which equals C z^(kappa/(1+sigma+kappa)). If z is not sufficiently small,
the trivial occupation bound1 proves (PVB3.1) after increasing the constant.
No claim is made that the right side depends only on |E|.

## PVB4. The all-scale lower bound excludes the FVA strip geometry

In `finite_variation_annular_obstruction_20261025.md`, frozen blob
`54dfcd09a6d820d3cea76063709fff7f24517c79`, the receiving set on [3,4] is
contained in the above fan after translating time, with

    0<sigma<1,       k=h^(sigma/2),       rho=C_* h^(1+sigma),       R=3.

For every actual full-class process, (PVB3.1) consequently gives

    E int_3^4 1_{t<tau}1_(E_h)(t,X_t)dt
       <=C [h^(sigma/2)
         +h^((1-sigma^2/2) kappa/(1+sigma+kappa))] ->0. (PVB4.1)

Both exponents are strictly positive. The stopped notation means the
occupation during the translated unit window before its stopping time; an
already stopped path contributes zero afterward. The estimate is uniform in
its incoming state and all admissible coefficient dependence.

Thus adding a fixed full stable lower bound cannot preserve the positive
occupation conclusion of FVA for the same shrinking strips. The obstruction
does not extend merely by adding common small jumps and appealing to their
small total variation. This is a concrete positive use of every small scale,
not an argument from the behavior of a singular weak limit.

## Remaining limitation

PVB3 treats prescribed lattice fans, and PVB4 rules out one explicit
quantization geometry. Arbitrary measurable receiving sets in (t,x) need not
have an efficient cover of this form. No uniform covering theorem, general
projected UI estimate, or unconditional Holder theorem is obtained here.
