# The critical reference kernel has a conservative convolution flow

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **KCO**, version 2.
Status: new exact auxiliary theorem; independent audit requested.
The proof is self-contained. No native reaction estimate or target
Hölder theorem is claimed.

The positive kernel K_a=int_a^infinity p_t dt/t has infinite total
mass. Nevertheless increasing its lower age is EXACTLY a common
probability convolution. Its conservative generator contains a stable
core and a finite-rate resolvent mixture. This differs from IAG's
comparison with the stable core alone, in which the omitted resolvent
part appears as an age-bulk force.

## 1. Statement and conventions

Let P_t be the isotropic stable probability semigroup with generator
L_0, order 0<sigma<2, density p_t, and Fourier symbol

    hat p_t(xi)=exp[-t psi(xi)],   psi(xi)=c_sigma |xi|^sigma.

Use the exact convention of IRA; the positive constant c_sigma is
absorbed in psi. Define the critical kernel

    K_a(x)=int_a^infinity p_t(x)dt/t,       a>0.

For every 0<a<b there exists a symmetric probability measure Q_(a,b)
on R^d such that

    K_b=Q_(a,b)*K_a,                                  (KCO1)
    Q_(a,c)=Q_(b,c)*Q_(a,b),    a<b<c.

The convolution includes every spatial tail. It is not a normalized
truncation of K_a. Its Fourier transform is

    hat Q_(a,b)(xi)
       =E_1(b psi(xi))/E_1(a psi(xi)),   xi!=0,
    hat Q_(a,b)(0)=1,
    E_1(x)=int_x^infinity e^(-u)du/u.                  (KCO2)

There is ONE probability measure rho on (0,infinity), independent of
a,b,d,sigma, such that the exact conservative age generator is

    A_a=L_0+(1/a)(R_a-Id),
    R_a=int_(0,infinity) s(s-a L_0)^(-1) rho(ds)
        =int rho(ds)int_0^infinity e^(-r)P_(a r/s)dr.  (KCO3)

R_a is a probability convolution, hence its added jump rate is exactly
1/a. At every positive age,

    partial_a K_a=A_a K_a=-p_a/a.                     (KCO4)

Pointwise positive deletion and a conservative convolution evolution
are compatible here because the conserved total kernel mass is
infinite. No finite probability density is being assigned a negative
total derivative.

## 2. An elementary reciprocal representation

Define

    G(x)=e^x E_1(x)=int_0^infinity e^(-u)/(x+u)du,
    r(x)=1/G(x)=e^(-x)/E_1(x),       x>0.             (KCO5)

We prove, without invoking a characterization theorem for Bernstein
functions, that

    r(x)=x+int_(0,infinity) x/(x+s) rho(ds),
    rho((0,infinity))=1.                             (KCO6)

Approximate the exponential probability measure e^(-u)du by finite
probabilities nu_n supported at finitely many positive, distinct
points t_(n,j), so that

    int t nu_n(dt)->1,
    G_n(x):=int (x+t)^(-1)nu_n(dt)->G(x), x>0,
    G_n(0)->infinity.

For example round U with exponential law upward to the mesh 1/n
on [0,n], and put the tail U>n at n+1/n. The first moments converge
by exponential-tail domination, bounded convergence gives the
positive-x resolvents, and the portion U in [1/n,1] gives a harmonic
sum tending to infinity at x=0.

For a finite probability nu_n=sum_j w_j delta_(t_j), write
0<t_1<...<t_N. The rational function G_n has poles at -t_j.
On each interval (-t_(j+1),-t_j) it is strictly decreasing, with
limits +infinity and -infinity, respectively. It therefore has one
simple zero -s_j in that interval, and no other zeros: its numerator
has degree N-1. Its derivative at each zero is strictly negative.

Consequently r_n=1/G_n has simple poles -s_j with NEGATIVE residues.
Partial fractions, r_n(0)>0, and the large-x expansion give

    r_n(x)=x+a_n+sum_j c_j x/(x+s_j),
    a_n=1/G_n(0)>0,      c_j>0,
    a_n+sum_j c_j=int t nu_n(dt).                    (KCO7)

For completeness, the coefficient of x is one because nu_n has mass
one. If R_j<0 is the residue at -s_j, choose c_j=-R_j/s_j>0.
After subtracting those terms and x, the remaining constant is fixed
by evaluation at x=0. Expansion
G_n(x)=x^(-1)-(int t nu_n)/x^2+O_n(x^(-3)) gives the last identity.

The positive measures rho_n=sum_j c_j delta_(s_j) have bounded mass,
with masses tending to one because a_n->0. Take a weakly convergent
subsequence on the compactified interval [0,infinity]. For fixed x>0,
the function x/(x+s), continued by zero at infinity, is continuous.
Passing to the limit in (KCO7) gives

    r(x)=x+rho({0})+int_(0,infinity)x/(x+s)rho(ds).

Since G(0+)=infinity, r(0+)=0. Monotone convergence as x decreases
to zero excludes rho({0}). Also

    G(x)=1/x-1/x^2+O(x^(-3)),
    r(x)-x->1,                  x->infinity.

The first formula follows directly by expanding 1/(x+u) with its
positive integral remainder and using the first two exponential
moments. Monotone convergence as x increases to infinity now shows
that the mass of rho on (0,infinity) is one. Thus no mass was lost
at infinity, and (KCO6) is established. Uniqueness is not needed for
the construction, although it also follows from Stieltjes-transform
uniqueness.

## 3. A direct compound-Poisson construction of the age transition

Differentiate E_1(tx) in t. The exact logarithmic relation is

    -partial_t log E_1(tx)=r(tx)/t.

Therefore

    E_1(bx)/E_1(ax)
      =exp[-int_a^b r(tx)dt/t].                       (KCO8)

Using (KCO6), its exponent equals

    int_a^b r(tx)dt/t
      =(b-a)x+int_0^infinity (1-e^(-x y))Pi_(a,b)(dy),

    Pi_(a,b)(dy)
      =[int_a^b dt/t int rho(ds)(s/t)e^(-s y/t)]dy.
                                                               (KCO9)

Every integral is nonnegative, so Tonelli justifies the calculation.
Pi_(a,b) has EXACT total mass log(b/a). Hence the right side of
(KCO8) is the Laplace transform of the elementary random variable

    S_(a,b)=(b-a)+sum_(j=1)^N Y_j,
    N~Poisson(log(b/a)),
    Law(Y_j)=Pi_(a,b)/log(b/a),                        (KCO10)

with all variables independent. No finite mean of S_(a,b) is assumed.
Set

    Q_(a,b)=E[P_(S_(a,b))].                           (KCO11)

This is a symmetric probability measure; in fact it has a positive
smooth density because S_(a,b)>=b-a>0. Equation (KCO2) follows from
the stable Fourier multiplier and (KCO8). The Chapman-Kolmogorov
identity follows from multiplication of its Fourier transforms,
or directly by adding independent subordinator increments on
disjoint logarithmic age intervals.

The Fourier transform of K_a, as a tempered distribution, is
E_1(a psi(xi)). This multiplier is locally integrable at xi=0:
its singularity there is logarithmic. The formula follows by
positive age integration against Schwartz Fourier tests; the
large-age stable density bound makes the physical pairing finite.
Multiplying by (KCO2) proves (KCO1) distributionally. Both sides
are positive locally integrable functions, and K_a is bounded at
fixed a, so the convolution is an ordinary finite integral at
each point. Continuity gives pointwise equality.

Differentiating (KCO8) in its upper endpoint gives the convolution
generator with Fourier multiplier -r(a psi)/a. By (KCO6) this is
exactly (KCO3), and multiplication by E_1(a psi) gives
-e^(-a psi)/a. This proves (KCO4), including its full stable part
and its finite-rate resolvent part.

## 4. The IAG age bulk is a positive resolvent difference

IAG's complete stable-core identity was

    L_0 K_a=-p_a/a+H_a,
    H_a=int_a^infinity p_t dt/t^2>=0.

Comparison with (KCO3)--(KCO4) yields the exact positive identity

    R_a K_a=K_a-a H_a
       =int_a^infinity p_t (t-a)dt/t^2>=0.           (KCO12)

Thus H_a=(K_a-R_aK_a)/a. Treating the amplitude derivative as the
stable channel L_0 plus a force is correct, as in IAG. Treating it
instead as the full conservative channel A_a is also correct.
The latter channel includes additional jumps with total rate 1/a;
that rate and its receiving states cannot be discarded.

This is not a repair of the actual physical marked diagonal. The
original q_w physical channel is not A_a, and multiplication by
a terminal k(W) generally prevents common output convolution.

## 5. Fixed terminal weights: exact input-side bridge

Take a fixed bounded positive integrable terminal k and put

    Z_a(v)=(K_a*k)(v),
    P_a^k(v,dw)=K_a(w-v)k(w)dw/Z_a(v).

All quantities are finite, with positive normalizers. Symmetry and
(KCO1) imply

    Z_b=Q_(a,b)*Z_a.

Consequently

    B_(a,b)^k(v,dv')
       =Q_(a,b)(dv'-v) Z_a(v')/Z_b(v)

is a probability kernel, and the EXACT factorization is

    P_b^k(v,dw)=int B_(a,b)^k(v,dv') P_a^k(v',dw).    (KCO13)

This bridge acts on the INPUT velocity v. It does not imply that
the original prior on (X,V,I) has been kept fixed after the
intermediate transition. Therefore (KCO13) alone is not a
data-processing theorem for the native observed F=X+tau W.

## 6. Coevolving terminal weights: an exact common velocity-output bridge

Fix a terminal reference age b_*>0 and a bounded positive integrable
function k_*; use the actual soft-exponential k_* when uniform
relative derivatives are needed. For 0<a<=b_* define

    k_a=Q_(a,b_*)*k_*,        k_(b_*)=k_*,
    Z_*(v)=(K_(b_*)*k_*)(v).

By (KCO1) and symmetry,

    K_a*k_a=Z_*       for EVERY 0<a<=b_*.             (KCO14)

The normalizer is independent of a. Define the confined probability
experiment and common velocity-output transition by

    Pi_a(v,dw)=K_a(w-v)k_a(w)dw/Z_*(v),

    H_(a,b)(w,dw')
       =Q_(a,b)(dw'-w) k_b(w')/k_a(w),
                   0<a<b<=b_*.

The harmonic identity k_a=Q_(a,b)*k_b says that H_(a,b) is a
probability kernel. Direct positive Fubini proves

    Pi_a H_(a,b)=Pi_b.                               (KCO15)

This is a genuine COMMON Markov transition in the variable W.
If W itself is observed, it contracts all usual finite-prior
convex discrimination functionals. But the native observation is
F=X+tau W, with hidden X and varying tau. The ratio
k_b(W')/k_a(W) is then hidden-state dependent. It must not be
called a common observed-F channel without another argument.

On bounded smooth velocity tests, the forward Doob generator is

    A_a^k phi=[A_a(k_a phi)-phi A_a k_a]/k_a,
    partial_a k_a=-A_a k_a.                          (KCO16)

It is conservative. Its stable core and full resolvent receiving
part are retained. This formula concerns reference age, not the
original physical generator.

If |D^j k_*|<=C_j k_* for j=1,2, positivity of convolution gives
the SAME relative derivative bounds for k_a, uniformly in a.
Thus the soft-exponential choice retains these particular
regularity estimates, even though its far-tail shape changes.

## 7. The velocity bridge retains a native displacement moment

For this section take the actual soft-exponential
k_*(w)=exp(-<w>^beta), 0<beta<1, and choose b_*>AH for the kinetic
trace a=A tau, 0<tau<=H. The upper asymptotic for Z_* below uses
this decay; it is not asserted for every bounded integrable k_*.
Here b_* and k_* are fixed, while a may approach zero. For the native
g(v)=c< v >^(-d-sigma), stable kernel comparison gives

    Z_*(v) asymp <v>^(-d),
    sup_v g(v)/Z_*(v)<infinity.                      (KCO17)

For the lower bound restrict the k_* integral to a fixed ball and
use K_(b_*)(v-w)>=c< v >^(-d). For the upper bound split
|w|<=|v|/2 from its complement; K_(b_*) is bounded and k_* has
faster than polynomial tails. Bounded v follows by positivity
and continuity. All constants may depend on the fixed b_*,k_*.

Also int k_a=int k_* for every a, by probability convolution. For
0<p<=min(1,d) and every v, split the moment integral into
|w|<=2(1+|v|) and its complement. The first part is at most

    C(1+|v|)^p int K_a(w-v)k_a(w)dw
       =C(1+|v|)^p Z_*(v).

In the second part |w-v|>=|w|/2 and IRA's full kernel bound gives

    |w|^p K_a(w-v)<=C |w|^(p-d)<=C.

Thus, uniformly in 0<a<=b_*,

    g(v)int |w|^p Pi_a(v,dw)
       <=C g(v)(1+|v|)^p+C g(v)/Z_*(v)
       <=C.                                         (KCO18)

For any finite original population mu on (X,V,I), use the exact
finite observation measure

    g(V)mu(dX,dV,dI) Pi_a(V,dW) gamma(dZ),
    F=X+tau W+epsilon Z.

Its parent marginal is EXACTLY g(V)mu. Consequently, when epsilon<=tau,

    E |F-X|^p <=C tau^p mu(1),
    E |I-theta(t,X)|=int g(V)|I-theta(t,X)|dmu.        (KCO19)

This supplies the same displacement-moment and bad-parent-fidelity
inputs used in IRA's native fine classifier. Therefore the existing
classifier proof gives its constant fine budget for this velocity
bridge, in the same fixed-prefix/native limit order. No new modulus
for a Bellman field is used.

On the original buffered source strip, a=A tau stays in a compact
subinterval of (0,b_*). The function k_a is positive and jointly
continuous on that compact age set and compact W sets. Its compact
lower bound, the same property of K_a, and (KCO17) give the original
predictor-uniform positive product-source floor by the exact compact
restriction in IRA8. All original source tails remain present.

These two positive interfaces do NOT prove a signed current estimate.
They apply to the velocity bridge, whose Doob channel is common in
hidden W but not automatically in the observed F.

## 8. The genuine characteristic correction remains

For a=A tau, the new likelihood uses K_a(y)k_a(W) and the fixed sender
g(V)/Z_*(V), with no scalar 1/z normalization. Its original physical
current must be recomputed using that sender ground and the SAME
posterior. The reference derivative and actual ballistic y transport
produce, before any estimate,

    -(sigma+1)L_a/tau-D_k/tau
                  -A E[(A_a k_a)(W)/k_a(W) (I-u)^2]. (KCO20)

Here L_a and D_k are defined with the new experiment and its ONE
posterior, and L_a has p_a in place of K_a. The last term is the
actual coevolving-terminal force from (KCO16). It cannot be omitted
by appealing to conservative W evolution: the measured coordinate
also contains hidden X and the changing kinetic scale tau.

One can obtain a genuinely common OUTPUT-F bridge instead by using
the spatial kernel identity

    tau^(-d)K_a((F-(X+tau V))/tau)=K_eta(F-(X+tau V)),
    eta=a tau^sigma=A tau^(sigma+1),

coevolving an output terminal h_eta with Q_(eta,b_*), and normalizing
by (K_(b_*)*h_*)(X+tau V). The normalizer is invariant under the
native ballistic transport. However that is a different observation
family, and (KCO18)--(KCO19) do not give it a scale-tau displacement
moment. Its actual fine budget and the positive conservative
reference Brier heat must be assessed separately. No transfer of
the velocity-bridge fine theorem to that spatial bridge is asserted.

## 9. The coevolving-terminal force has an exact critical clock

The soft-exponential terminal satisfies L_0 k_*>=-C k_* for a
fixed C>0. On |w|<=1 this follows from even Taylor expansion and
the bounded first two relative derivatives; on |w|>1 retain the
nonnegative incoming term and the finite outgoing stable rate.
Convolution with the probability Q_(a,b_*) preserves this lower
bound and commutes with L_0, so

    L_0 k_a>=-C k_a,             EVERY 0<a<=b_*.

Differentiating e^(Ct)P_t k_a, or directly integrating its
nonnegative derivative, then gives

    P_t k_a>=e^(-Ct)k_a.

Insert this inequality in the FULL probability resolvent mixture
in (KCO3). It yields

    R_a k_a>=k_a int s/(s+aC)rho(ds).

Consequently the exact representation (KCO6) proves

    A_a k_a>=-[r(aC)/a] k_a,
    -A(A_a k_a)/k_a<=r(CA tau)/tau
       =1/[tau e^(CA tau)E_1(CA tau)].               (KCO21)

This is a coefficient-one logarithmic critical clock as tau tends
to zero, with no arbitrary multiple of 1/tau inserted. Its exact
integrating factor is E_1(CA tau), since

    partial_tau log E_1(CA tau)=-r(CA tau)/tau.       (KCO22)

Thus the last force in (KCO20) is bounded by this clock times the
SAME observation risk. This does not pay the remaining D_k/tau
terminal dilation, and it is not a substitute for checking the
original physical-current estimate with sender g/Z_*.

## Provenance, dependencies, and next action

The critical kernel and its stable bounds are IRA v1,
`7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`, with written audit
`ebf58f6e42f316835b57dc2f2dcacd05c60f0fe0`. The stable-core force
comparison is IAG v2, `307e76b86c07e61a57a6605420b1705007251734`.
The native moment/classifier transfer retains their explicit
finite-prefix limit and original source assumptions.

The author derived the reciprocal representation, probability
convolution, generator, and input-side bridge. Root proposed the
coevolving terminal bridge and identified its observed-coordinate
restriction. The author proved its uniform native displacement
moment and recorded the actual characteristic correction. Root
derived the lower-generator/resolvent bound (KCO21); the author
reconstructed its signs and exact integrating factor. These
are new written auxiliary results, not formal verification or a
complete target solution.

Next concrete action: estimate the SIGNED COMBINATION in (KCO20) on
the same native family, retaining its physical current and every
resolvent receiver; alternatively determine the exact fine cost of
the genuinely common spatial-output bridge. For centered
discrimination without any terminal weight, apply (KCO1) only
after establishing finite centered energy and its exact source law.

Version 1, Git blob `735f7fde448eb5a0b5752594d991f8e1ce8f34a5`, is
preserved in `../versions/lag_critical_reference_kernel_convolution_v1.md`.
Version 2 makes the terminal decay and b_*>AH scope explicit and adds
the checked algebra of (KCO21)--(KCO22). An audit of v1 alone does
not certify these added statements.
