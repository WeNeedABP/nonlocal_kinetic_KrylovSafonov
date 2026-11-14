# A frozen one-bit stable current has unbounded amplitude work

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **FBW**, version 1.
Status: complete auxiliary countertest; independent audit requested.
Scope: one fixed prior, one binary label, one fixed full even row, and
one stable observation channel whose amplitude varies. The prior is not
an actual native source population evolving under this row. No common
future reward or physical source chronology is asserted.

The conclusion excludes a generic attempt to pay the whole signed
amplitude current by one bounded bit-information potential. It does
not exclude the native signed physical-time/horizon gate.

## 1. Exact frozen experiment and current

Work on the one-dimensional torus of length 2pi, with normalized Haar
measure. Physical marks are still ALL real w, with

    nu(dw)=|w|^(-1-sigma)dw,       0<sigma<2.

The output translation is read modulo 2pi. Let P_a be the full stable
convolution, with

    P_a exp(i k y)=exp(-a c_sigma |k|^sigma) exp(i k y),
    c_sigma=int_R [1-cos w]|w|^(-1-sigma)dw>0.

The parent Y is uniform and I is one Bernoulli bit with
P(I=1|Y=y)=f(y). Observe F_a=Y+S_a modulo 2pi. Then

    p_a=1,       u_a=P_a f,       R(a)=E I-int u_a^2.

Let q(Y,I,w) be an increment-even row in [lambda,Lambda]. Put

    Q_w(a)=P_a E[q(Y,I,w)|Y],
    A_w(a)=P_a E[I q(Y,I,w)|Y],
    C_w(a)=A_w(a)-u_a Q_w(a)=Cov(I,q_w|F_a).

The exact reverse physical current of Bayes risk, keeping this prior
frozen while applying the original parent jump row to its observation
kernel, is

    J(a)=S(a)-D(a),
    S(a)=int nu(dw) int C_w(a,y) delta_w^2 u_a(y)dy,
    D(a)=int nu(dw) int Q_w(a,y)
                                [u_a(y+w)-u_a(y)]^2dy.       (FBW1)

The sign can be checked directly: the forward density derivatives are
L_w Q_w and L_w A_w. Differentiate int(a-a^2/p), use
delta_w^2(u^2)=2u delta_w^2u+(u_+-u)^2+(u_--u)^2, and use evenness in w.
The forward current is D-S; FBW1 is its negative.

The FULL stable negative square has a uniform amplitude budget:

    R'(a)=int nu(dw) int [u_a(y+w)-u_a(y)]^2dy,
    int_0^infinity D(a)da
       <=Lambda [R(infinity)-R(0)]<=Lambda/4.       (FBW2)

This is the ordinary stable energy identity. It retains all small and
large marks, including the constant row outside the selected shells.
The bit entropy is at most log 2, and R(a)<=1/4 for every amplitude.

We will construct one fixed tuple and, for arbitrarily large N, priors
and rows for which

    int_0^infinity S(a)da >=c rho sqrt(N)-C rho-1,
    int_0^infinity J(a)da
                         >=c rho sqrt(N)-C rho-Lambda/4-1.  (FBW3)

Here rho>0 is one fixed structural coefficient contrast, and c,C do
not depend on N. In particular this is a signed full-amplitude integral,
not just the sum of absolute selected scale terms.

## 2. One bit and one fixed radial profile

Fix N>=4, eta=N^(-1/2), and a small fixed d_0 in (0,pi/4). Let B be an
odd integer tending to infinity, and set n_j=B^j for 1<=j<=N. Define

    f_N(y)=1/2+(1/4)sin(eta sum_(k=1)^N cos(n_k y)),
    b_j(y)=-cos(eta sum_(k<j)cos(n_k y)) cos(n_j y). (FBW4)

Thus 1/4<=f_N<=3/4, |b_j|<=1. The conditional law of I is Bernoulli
with mean f_N. Because all n_j are odd, y->y+pi sends f_N to 1-f_N,
so E I=1/2 exactly.

Let

    E={z:pi-d_0<|z|<pi+d_0},       E_j=E/n_j.

For large B the even shells E_j are disjoint. Fix

    a_0=(lambda+Lambda)/2,
    0<rho<=(Lambda-lambda)/4,

and take the ONE row

    q(y,i,w)=a_0+rho(2i-1)b_j(y)  if w in E_j,
             a_0                 otherwise.       (FBW5)

It has the same bounds for every N and B. Its full stable tail and its
infinite-activity small-jump part outside these finitely many shells
are retained. No row or label is changed as the observation amplitude
a varies.

For w in E_j, the covariance in FBW1 is independent of the particular
w and has the exact expression

    C_j(a)=rho [(1-2u_a)P_a(f_N b_j)+u_a P_a b_j].   (FBW6)

This follows from I(2I-1)=I. The constant a_0 contributes no covariance.

## 3. A full-amplitude lacunary separation lemma

Define the finite-shell operator

    B_j g=int_(E_j) delta_w^2 g nu(dw).

Its Fourier symbol is n_j^sigma beta(k/n_j), where

    beta(zeta)=2 int_E [cos(zeta z)-1]|z|^(-1-sigma)dz,
    |beta(zeta)|<=C min(|zeta|^2,1).                (FBW7)

The key bound, valid for EVERY nonzero real zeta, is

    |beta(zeta)|/|zeta|^sigma<=C.                   (FBW8)

The two strict order inequalities 0<sigma<2 are both used here.

For each j, the full signed contribution is

    W_j=int_0^infinity int C_j(a,y) B_j u_a(y)dy da. (FBW9)

The following limit is rigorous for fixed N as odd B tends to infinity.
Replace y by independent phases theta_1,...,theta_N. Average all phases
with index greater than j, freeze all phases with index less than j,
and apply the one-dimensional stable semigroup only in theta_j, at
amplitude r=a n_j^sigma. Then W_j tends to the corresponding integral
over r in (0,infinity), all independent lower phases, and theta_j,
with B_j/n_j^sigma replaced by the multiplier beta(ell) in theta_j.

Here are the details that justify both the full amplitude interval and
the nonlinearity in FBW6. The functions in FBW4 are analytic periodic
functions of their N phases and have absolutely summable phase Fourier
series. First truncate these series to finite phase polynomials. A
phase monomial m has real spatial frequency k_m=sum_i m_i B^i. For all
large B, any zero-frequency relation among the finitely many monomials
in a product is equivalent to its componentwise phase relation.

After expansion of FBW6 and FBW9, each amplitude integral is a constant
coefficient times

    n_j^sigma beta(k/n_j)
                   /[c_sigma sum_l |k_l|^sigma],

where k is the frequency of the factor B_j P_a f_N, and the denominator
contains that same |k|^sigma. A term with k=0 is zero. FBW8 bounds this
ratio uniformly in B and in every frequency. Thus absolute phase
Fourier tails give a uniform error tending to zero with the polynomial
cutoff, even though the amplitude interval is (0,infinity).

For the finite polynomials, divide frequencies by n_j. Modes with a
nonzero index above j have a diverging scaled frequency and make the
displayed ratio tend to zero. If every mode has indices below j, its
numerator is quadratic in k/n_j, while the denominator contains its
sigma power; the ratio tends to zero since sigma<2. The remaining
terms have some nonzero jth index and converge exactly to the stated
stable-in-the-jth-phase expression. This proves the separation lemma
by finite sums and then the uniform absolute Fourier-tail bound.

The lemma does not assume independence of the real phases at finite B,
and does not discard amplitudes between the selected scales.

## 4. Each radial shell earns a positive N^(-1/2) contribution

Write

    J_0(t)=(1/2pi)int_0^(2pi) cos(t cos theta)dtheta,
    K_j=J_0(eta)^(N-j),
    A=eta sum_(k<j)cos theta_k,
    f_0=1/2+(1/4)K_j sin A,
    v=(1/4)K_j cos A.

The averaged input seen in the jth phase is

    f_j(theta)=1/2+(1/4)K_j sin(A+eta cos theta)
              =f_0+eta v cos theta+O(eta^2).        (FBW10)

The O(eta^2) remainder is uniform in A and j in the absolutely summable
Fourier norm of theta. This follows directly by expanding
cos(eta cos theta) and sin(eta cos theta). In this phase
b_j=-cos A cos theta. Put m_r=exp(-c_sigma r). The stable posterior and
the covariance have leading terms

    u_r=f_0+eta v m_r cos theta+O(eta^2),
    C_j(r)=-2rho f_0(1-f_0) cos A m_r cos theta
                                                    +O(rho eta). (FBW11)

For the second formula use the exact FBW6, not a commutator approximation.
In particular the observation scale is comparable to n_j^(-1); no
vanishing scale ratio has been spent to preserve b_j.

Let

    c_E=-beta(1)=2 int_E(1-cos z)|z|^(-1-sigma)dz>0.

The shell action on the leading posterior term is
-c_E eta v m_r cos theta. After theta and r integration the leading
contribution is therefore

    rho eta * c_E K_j/(8 c_sigma)
                     E_[lower phases][f_0(1-f_0) cos^2 A].  (FBW12)

The remainder in the full integral is O(rho eta^2), uniformly in N,j.
One way to check this without a false uniform-in-r remainder integral
is to use FBW8 in the one-dimensional phase Fourier series. The shell
annihilates constants; its integral against the stable semigroup is
bounded on the absolute Fourier norm. All terms containing the
O(eta^2) remainder in FBW10 or the O(eta) covariance correction then
cost at most C rho eta^2. The leading action is itself O(eta).

The lower bound in FBW12 is uniform. First f_0(1-f_0)>=3/16. Also

    J_0(eta)>=1-eta^2/4,
    K_j>=(1-1/(4N))^N>=c_*>0.

Finally

    E cos^2 A=[1+J_0(2eta)^(j-1)]/2>=1/2,

because J_0(2eta)>=1-eta^2>0 for N>=4. It follows that the limit of W_j
is at least c rho eta-C rho eta^2, with c,C independent of N,j.
Choose B sufficiently large, after N is fixed, that the sum of all
separation errors is at most one. Summing over j gives the first
inequality in FBW3. FBW2 gives the second.

The numerical factor in FBW12 is also directly checkable: the product
of the leading terms in FBW11 is
2rho c_E eta f_0(1-f_0)cos A v m_r^2 cos^2 theta; the two integrals are
int cos^2 theta=1/2 and int_0^infinity m_r^2dr=1/(2c_sigma).

## 5. Finite amplitude intervals and an exactly decoded fine bit

For each finite N,B all the integrals above converge. The positive
signed work can therefore be captured, up to an arbitrarily small
error, on a finite interval 0<a_-<a_+<infinity. By taking B large it
can be captured inside (0,1): all frequencies are integer multiples of
B, so the contribution above amplitude one tends to zero. An ordinary
clock C_0 int_(a_-)^(a_+)R(a)da is then bounded by C_0/4 and does not
repair the uniform one-bit bound.

The conditional Bernoulli prior is already enough to disprove an
all-prior bounded-potential estimate. A stronger fine version is
available at negligible extra cost. For fixed N,B and the chosen
positive amplitude interval, choose binary periodic functions chi_m
whose cell averages converge to f_N, so chi_m converges weak-* to f_N
in L-infinity. Take I=chi_m(Y) deterministically and replace FBW5 by

    q_m(y,w)=a_0+rho(2chi_m(y)-1)b_j(y)  on E_j.

This is now one common Borel row depending only on y and w. Stable
convolution at a>=a_->0 gives uniform convergence of P_a chi_m and
P_a(chi_m b_j), including the derivatives needed for the finite-shell
terms. The full negative-square term converges as well: at this
positive floor the stable derivatives bound small shifts quadratically,
and large marks have finite rate. Thus the signed current integral on
[a_-,a_+] converges to its Bernoulli counterpart. Yet the fine risk is
now R(0)=0, since I is exactly determined by Y. The full negative
amplitude budget remains at most Lambda/4.

This strengthens the scope of the countertest but does not introduce
physical chronology or a same-future native reward.

## 6. Exact excluded inference and the native question left open

There is only one bit I, one stable output F_a, and one radial row q
throughout each example. Nevertheless, a structural bound of the form

    int_(a_-)^(a_+) J(a)da
       <=C * (a bounded one-bit information budget)
          +C_0 int_(a_-)^(a_+)R(a)da
          +C_1 int_(a_-)^(a_+)D(a)da

cannot hold for all frozen priors and all bounded even rows. Every
quantity on the right is bounded independently of N, while the left
can grow like sqrt(N). Nor does a rank-one description of the label
remove the observation-dependent modulation b_j from the radial row.

The test also retains the favorable physical square; it does not
manufacture the failure by dropping that square. A critical or larger
amplitude clock, such as int R(a)da/a, is a different assertion and is
not excluded here.

For a frozen kinetic interpretation take one outgoing horizon h=1,
parents V=0, X=Y in the deterministic fine-bit version, and observe
F=X+V+S_a. The physical velocity jump w shifts F by w, and the common
row q_m(x,w) is increment even. This identifies the exact algebraic
current tested here. It does NOT assert that the frozen parent law is
an actual native source law at every physical time, that it obeys the
same-field curvature budgets, or that its bit is delivered by one
common future spatial reward. The torus calculation likewise supplies
no counterexample to the Euclidean classical target.

What remains potentially usable is the native relation between physical
time, the fixed future reward, actual receiving/source populations, and
the observation horizon. A shared-information argument must use one of
those additional constraints. The single-bit entropy bound alone cannot
replace the signed native chronology gate.
