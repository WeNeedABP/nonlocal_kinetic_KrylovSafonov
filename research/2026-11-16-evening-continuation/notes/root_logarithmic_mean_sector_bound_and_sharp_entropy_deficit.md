# A logarithmic-mean sector bound and an explicit kinetic entropy deficit

Date: 2026-11-16 UTC. Author: /root.
Identifier: **LMS26**, version 1.
Status: complete auxiliary candidate; independent review requested.

The existence of a strict arbitrary-contrast phase entropy deficit is
inherited FHB. The new candidate here is an elementary sharp pair
comparison, a single-shear kernel reflection, and the resulting explicit
coefficient. No density, unblurred overlap or classical target theorem
is asserted. A negative subtracted coefficient in an exact flowed
equation is allowed below; it is never called an elliptic physical row.

## 1. Statements and exact scope

Write sigma=2s in (0,2), S=lambda+Lambda, R=Lambda-lambda and

    c=S/4,   theta=(R/S)^2,   delta=1-theta=4lambda Lambda/S^2,
    Q=d(1+2/sigma).

Normalize the isotropic stable measure nu_sigma by its symbol
-|eta|^sigma. Raw target normalization only changes the corresponding
coefficients by the same fixed dimensional factor.

Let (X,V) be an EXISTING conservative kinetic semimartingale on a
bounded time interval, with X'=V, no continuous velocity martingale,
zero symmetric-truncation drift, and actual predictable compensator

    q_t(omega,w) nu_sigma(dw)dt,
    lambda<=q_t<=Lambda,       q_t(omega,w)=q_t(omega,-w).

History dependence is permitted. Assume a finite initial moment of
one beta in (0,min(1,sigma)). This pays logarithmic tails and physical
time continuity; no unweighted first velocity moment is required.

Define the SINGLE-shear probability convolution P_h by

    Khat_h(xi,eta)=exp[-c int_0^h |eta-r xi|^sigma dr],
    rho(t,h)=P_h Law(X_t,V_t),
    E(t,h)=int rho(t,h) log rho(t,h).

Then the candidate establishes, distributionally for h>0 and with
the continuous positive-height representative,

    (partial_t-partial_h)E(t,h)<=theta Q/h.             (LMS1)

For every 0<=s<t and h>0 it follows that

    E(t,h)<=E(s,h+t-s)+theta Q log[(h+t-s)/h],          (LMS2)

and therefore

    E(t,h)<=log||K_1||_infinity
                 -delta Q log(h+t-s)-theta Q log h.   (LMS3)

In particular the pointwise positive-time phase entropy slope is
theta Q, with theta explicitly quadratic in relative contrast and
strictly below one at EVERY fixed positive ellipticity tuple.
The positive-entropy version adds a finite moment-dependent constant.

For the same law, the ordinary spatial stable convolution satisfies
at every fixed T>0

    Ent(p_h*Law(X_T))
       <=log||p_1||_infinity
          -delta (d/sigma)log[h+c T^(1+sigma)/(1+sigma)]
          -theta (d/sigma)log h.                      (LMS4)

This improves FCS26's coefficient 1-lambda/Lambda to theta.
Consequently the spatial cell entropy obeys

    H(floor(X_T/r))>=delta d log(1/r)-C_T.             (LMS5)

The phase cell entropy at each positive physical time obeys

    H(floor(X_t/r^(1+sigma)),floor(V_t/r))
                  >=delta d(sigma+2)log(1/r)-C_t.     (LMS6)

These are information and concentration conclusions. Singular
terminal laws and singular phase occupations remain possible.
No common projected row between different colors is inferred.

## 2. Logarithmic means control the complete latent pair

Let j,j'>0 be integrable functions on one probability space. Set

    rho=E j,  rho'=E j',  L=log(rho'/rho),
    D=(rho'-rho)L,
    D_joint=E[(j'-j)log(j'/j)].

Let a be one common real latent coefficient with |a-m|<=r and m>0.
It is not required that m-r be positive. Define

    J_a=E[a(j'-j)] L.

The logarithmic mean is

    ell(u,v)=(v-u)/(log v-log u)
            =int_0^1 u^(1-z)v^z dz,

with ell(u,u)=u. Each weighted geometric mean in this integral is
jointly concave. Hence

    E ell(j,j')<=ell(rho,rho').                        (LMS7)

Weighted Cauchy--Schwarz gives

    |E[(a-m)(j'-j)]|^2
       <=r^2 E[(j'-j)^2/ell(j,j')] E ell(j,j')
       <=r^2 D_joint ell(rho,rho').

Multiplication by L^2, and L^2 ell(rho,rho')=D, yield the exact
sector estimate

    J_a>=m D-r sqrt(D D_joint).                       (LMS8)

If D_joint is infinite the lower estimates below are interpreted
in the extended sense; the kernels used later make it integrable.
If rho=rho', then D=J_a=0 and no division by zero is used.

Completing the scalar square in sqrt(D) gives

    J_a>=-[r^2/(4m)]D_joint.                          (LMS9)

Retaining half of the favorable term instead gives

    J_a>=(m/2)D-[r^2/(2m)]D_joint.                   (LMS10)

Both inequalities are valid for a single mark-dependent coefficient
because at that mark it is the SAME latent a at the two outputs.
No coefficient derivatives, finite rank, or binary-label replacement
are present.

For an original label q in [lambda,Lambda], use m=S/2 and r=R/2
in LMS10. The result is

    J_q>=(S/4)D-[R^2/(4S)]D_joint
        =c[D-theta D_joint].                         (LMS11)

This exact inequality is also sufficient for the focal conclusion.

## 3. Sharpness of the universal pair ratio

For lambda<Lambda, take a two-point latent probability with weights

    (Lambda/S,lambda/S),

let j identically equal one, and assign

    q=(lambda,Lambda),
    j'=(1+epsilon S/R,1-epsilon S/R),
    0<epsilon<R/S.

Then rho=1, rho'=1+epsilon and

    E[q(j'-j)]=0,       J_q=0,
    D=epsilon log(1+epsilon),
    D_joint/D -> S^2/R^2 as epsilon decreases to zero. (LMS12)

Thus ANY universal comparison

    J_q>=A D-B D_joint,       A>0, B>=0,

must have B/A>=R^2/S^2. LMS11 attains this smallest possible ratio.
This is sharpness of this pair interface, not sharpness of the
entropy dimension of actual kinetic laws or of the target exponent.

The pair can also be realized by one fixed strictly positive
integrable smoothing kernel: the likelihood ratio between two
different output points takes values on both sides of one, and the
two displayed ratios lie in that range for sufficiently small
epsilon. Choose the two prior locations on a fixed compact segment
and normalize their weights by the kernel values at the first
output. A common normalization multiplies D,D_joint,J equally.
This is the same exact likelihood construction as BIP26, without
any native dynamic assertion. Smooth scalar coefficients can attain
the two prescribed endpoint values at those distinct prior points.

## 4. The single-shear kernel and its exact reflection

Put D_r w=(-r w,w). The kernel has

    partial_h P_h=c L_(D_h)P_h,
    K_h(x,v)=h^(-Q)K_1(x/h^(1+1/sigma),v/h^(1/sigma)). (LMS13)

It is a positive smooth probability density. One direct construction
subordinates Gaussian noises along the directions D_r, r in [0,h].
Two separated subintervals have strictly positive stable-clock masses
almost surely, and their directions span phase space. Conditional
Gaussian covariances are therefore positive definite. This proves
strict positivity. Fourier coercivity, or the same construction,
gives the smooth bounded kernel and all bounded derivatives.

The weighted L1 derivative bounds required for weak chains follow
from the same argument used in FRA6. On each compact h interval,
the covariance is bounded below by a fixed multiple of the smaller
of two separated clock masses and above by a constant times the
total clock mass. Stable positive clocks have all negative moments
and positive moments of order below sigma/2. Gaussian derivative
bounds, Holder with a spare exponent, and gamma<sigma therefore
give weighted L1 derivatives with weight 1+|z|^gamma. This uses a
single direction interval; two separate slope families are unnecessary
for these kernel properties.

Define the linear involution

    R_h(x,v)=(-x-hv,v).

It has absolute determinant one and

    R_h D_r w=D_(h-r)w.

The uniform r integral in the characteristic exponent is invariant
under r -> h-r. Therefore

    K_h(R_h z)=K_h(z).                               (LMS14)

For a density k define

    D_D(k)=(1/2)int dz int nu_sigma(dw)
           [k(z+Dw)-k(z)]log[k(z+Dw)/k(z)].

Changing z by R_h and using R_h D_0=D_h gives

    D_0(K_h)=D_(D_h)(K_h).                           (LMS15)

The exact auxiliary entropy chain and kinetic scaling give

    c D_(D_h)(K_h)=Q/h,
    D_0(K_h)=Q/(c h).                               (LMS16)

In particular both endpoint-direction kernel dissipations are finite.
This comparison is about the KERNEL. It is not the false assertion
that endpoint dissipation of every smoothed output is controlled by
its kinetic dissipation. A spatial atom with smooth velocity remains
a countertest to that latter assertion.

## 5. Exact physical equation and proof of LMS1

At fixed physical time, retain the complete actual history as latent
variable. Set j_omega(z)=K_h(z-Z_t(omega)), and define

    A(t,h,z,w)=E[q_t(omega,w)j_omega(z)]/rho(t,h,z).

The original stable row is even. Its smoothed forward equation and
the explicit transport commutator give

    T rho=L^*_(A-c)rho+c L_(D_h)rho,
    T=partial_t+v.grad_x.                            (LMS17)

Indeed xi.partial_eta of the kernel exponent equals
c(|eta|^sigma-|eta-hxi|^sigma), exactly as in FRA's flowed equation.
The convolution of the original jump term is justified using the
paired centered second difference of K_h and bounded q. No original
coefficient derivative is taken.

For the original label q-c the midpoint is

    S/2-c=c,

and its deviation from c is at most R/2. This remains true if
lambda-c<0, which occurs at large contrast. LMS9 is a scalar
inequality for a real bounded label and needs only the POSITIVE
midpoint c. There is no assertion that A-c is an elliptic Markov
generator and no positivity argument is applied to that separated
term.

Test LMS17 with 1+log rho. Apply LMS9 at each physical pair with
m=c, r=R/2. After integration, the complete joint production equals
the production of K_h, since translating its center by any Z_t
does not change that integral. Thus

    partial_t E+c D_(D_h)(rho)
                 <=[R^2/(16c)]D_0(K_h)
                 =theta Q/h.                       (LMS18)

The same auxiliary flow has

    partial_h E=-c D_(D_h)(rho).

Substitution proves LMS1. This proof pays the complete latent
information through the kernel and its reflection. It does not
discard a physical or auxiliary face. The explicit coefficient
is below one because R<S when lambda>0.

The comparison has not used a common coefficient factorization,
small contrast, regularity of the actual row, or a bound on its
mark complexity. It also has not obtained a uniform-in-h entropy
bound unless Lambda=lambda.

## 6. Weak chains, all tails, and characteristics

Here are the limiting interfaces used in LMS13--18. They are included
because allowing a signed separated coefficient is legitimate only
inside the exact flowed equation, not as a new physical law.

On a fixed positive auxiliary interval, the weighted kernel bounds
make the complete physical derivative integrable in Galilean
coordinates. The combined commutator avoids a separate unweighted
first-velocity-moment term. The stable upper bound and evenness give
the usual conditional path maximal estimate and every moment of
order beta<sigma on bounded horizons. The position moment follows
by integrating V.

For logarithms add a disjoint static latent copy delta g(z)dz,
g proportional to exp(-<z>^gamma), 0<gamma<beta, with ORIGINAL label
lambda. Its smoothed contribution is delta P_hg, so the exact
posterior and auxiliary generator are preserved. The mass is
1+delta and the joint kernel production is (1+delta)D_0(K_h).
The midpoint and deviation bounds for q-c remain unchanged.

The physical error is precisely delta P_h(Tg-L_lambda g).
On a compact positive h interval its weighted L1 norm is bounded,
and P_hg>=C g there by restricting the convolution to a bounded
noise ball. The logarithmic error is therefore
O(delta[1+|log delta|]). Truncated logarithms and kinetic spatial
cutoffs now give ordinary integrated chain rules. Full jump tails
are retained; small-mark truncations are removed using the centered
second-difference weighted bounds at fixed positive h. The added
background is removed before sending the auxiliary lower endpoint
to zero.

For the auxiliary identity itself, the exact regularized chain and
Fatou first give finite integrated dissipation on compact h intervals.
The pair function (u-v)(log u-log v) is convex and positively
one-homogeneous. Its subadditivity bounds the dissipation of
rho+delta P_hg by that of rho plus delta times that of P_hg.
Dominated convergence then upgrades the limiting chain to equality.
For K_h, scaling makes its dissipation h^(-1) times a constant;
the finite entropy identity fixes that constant to Q/c and proves
LMS16 at every positive h. This is the explicit convexity bootstrap
also reconstructed in the current independent UPI audit.

At positive h, smoothed entropies are jointly continuous in (t,h).
On bounded sets this follows from narrow continuity and the bounded
kernel; at infinity a spare gamma moment controls negative entropy
against g and controls positive entropy by bounded density times
the tail mass. Pull back the distributional inequality LMS1 by
F(t,k)=E(t,k-t). Its left side becomes partial_t F. Mollification
on an interior rectangle and continuity therefore justify integration
along every characteristic, including physical endpoints by limits.
This gives LMS2. The kernel supremum and mass one give LMS3.

No limiting arbitrary-row law is constructed here. The statements
apply to every law already satisfying the displayed characteristics,
including explicit full-activity finite-perturbation laws uniformly
in their cutoff.

## 7. Focal spatial entropy with the same sharp pair ratio

Fix T and use the SAME original ballistic forecast

    Y_s=X_s+(T-s)V_s,    dY_s=(T-s)dV_s,
    Y_T=X_T.

Its d-dimensional jump compensator is

    (T-s)^sigma q_s(omega,u/(T-s))nu_sigma(du)ds.

Increment evenness removes the truncation-change drift. The remaining
multiplier stays in [lambda,Lambda] and may retain the full history.
Let a(s)=(T-s)^sigma and smooth Y_s by the ordinary stable p_h.
Apply LMS11 directly to the original latent coefficient. Since
D(p_h)=(d/sigma)/h and partial_h Ent=-D(output), one obtains

    (partial_s-c a(s)partial_h)Ent(p_h*Law(Y_s))
                  <=c theta a(s)(d/sigma)/h.           (LMS19)

Its characteristic is h(s)=h+c int_s^T a(u)du. The exact incoming
face is the convolution of Law(X_0+T V_0) at height
H=h+c T^(1+sigma)/(1+sigma). The kernel supremum bounds that
entropy by log||p_1||_infinity-(d/sigma)log H. Integrating the
forcing yields theta(d/sigma)log(H/h), proving LMS4.

The terminal degeneration a(T)=0 is harmless: the equation is
integrated in the original time variable and continuity gives the
endpoint. The same positive-background argument applies and retains
all physical tails. Conditional projected rows of two colors may
still be different, so LMS19 supplies no common-output law.

## 8. Quantization, dimension scope, and the unresolved target

For a probability input W and independent fixed stable noise N,
mutual information of W+rN is its output differential entropy
minus the noise differential entropy. Conditional on floor(W/r),
the normalized residual lies in one fixed unit cube. Its additive
channel information is bounded by a moment-reference entropy bound.
Thus H(floor(W/r)) is at least the channel mutual information minus
a fixed constant. The initial beta moment makes all the fixed-r
discrete entropies finite. This is the complete argument in UQC/FCS.
Applying it to LMS4 gives LMS5, and kinetic rescaling of K_h gives
LMS6. No unknown conditional velocity entropy is discarded.

Because these estimates hold under each retained past history, the
conditional argument in FCD26 also applies with the improved delta:
terminal spatial laws give zero mass to every countable union of
bounded sets of upper box dimension strictly less than delta d.
Equivalently their lower packing dimension is at least delta d,
under the countable-cover definition used in FCD26. This remains a
thin-set exclusion, not absolute continuity. Antiatomicity itself
was already known through the inherited CPC bound.

The requested classical Holder estimate is still unresolved. None of
LMS1--6 compares two original colors at the same spatial observation,
pays the native terminal-prior defect, or supplies a spatial decoder
noise upper rate. The sharper pair ratio identifies the exact loss
of this universal local entropy interface; a complete resolution
requires additional dynamic structure beyond it.

## 9. Provenance and independent-review obligations

- FHB, `../../2026-11-04-window/regularization_full_latent_entropy_deficit.md`,
  blob d8ca15327aefd82c61e24dd55f8010a4d5d8e2a0, already proves a
  strict arbitrary-contrast integrated phase deficit by the full
  posterior and a two-oblique comparison. Its audit is
  7d81efd69e931aa71e4e11e5af39d04ba1f07938.
- FRA, `../../legacy-root/notes/2026-10-27a/finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
  blob 2f510031b18ab0f23d485fe1b806a6c45185c454, supplies the exact
  flowed-operator calculation and the kernel derivative method.
  No finite-factorization density conclusion is imported.
- UPI v1, 6b63ce925e412a51594d1128dcd300a26730ec72, and its audit
  f9146997b0d61ee2f5b8f19da4e68c7e36918fcf reconstruct FHB and
  make the auxiliary-chain equality bootstrap explicit.
- FCS v1, 820d0e36331f650f21af7e331c415e7608c0bf29, separately
  audited at 2537ac680d59385e0b5cbe7311e489b9e1d3c025, proves the
  characteristic/focal interfaces with the older pair coefficient.
- FCD v1, 54b133d65d334c789a8bc44d70b78f2c31fd6656, contains the
  separate conditional-history packing argument. Its current review
  status must be checked before treating that corollary as CHECKED.

The requested independent reconstruction should focus on the signed
effective coefficient in LMS17, the precise kernel reflection,
joint production rather than binary information, the constants in
LMS8--19, the weak logarithmic chains and every boundary face.
The sharpness assertion is restricted to the universal pair ratio.
Targeted comparison with prior entropy notes remains part of provenance
checking; no exhaustive claim about all historical files is made.
