# Partial position observation of the full natural law

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **PPC27**, version 1. Status: complete auxiliary proof;
separate audit requested. The exact Holder target remains unresolved.

The ambient natural law is retained in dimension D. Only its observation
and affine predictor use m<=D selected coordinates. This distinction lets
the observation-tail integrability threshold involve m while the actual
path-moment threshold involves D. It supplies an all-order original-color
linear pressure clock at positive noise, with an explicit divergent width
cost. It does not identify the projected process with the m-dimensional
natural law or assert a missing native coarse/fine interface.

## 1. Exact law, projection, and assertions

Fix 0<sigma<2 and integers 1<=m<=D. Let P be a fixed real m-by-D matrix
with PP^T=Id_m. Keep the constructed smooth ordinary full natural law

    X'=V in R^D,
    Q(t,X,V,w)=q(t,X,V,w) g_D(V+w)/g_D(V),
    g_D(V)=c<V>^(-D-sigma),
    lambda<=q<=Lambda, q(t,X,V,w)=q(t,X,V,-w),

where the jump multiplier Q is relative to
nu_D(dw)=|w|^(-D-sigma)dw. Every receiving mark, canonical natural drift
and true physical reset are retained. All assertions concern this SAME
full law. No rough-row existence result is being added.

Set x=PX, w_0=PV, so x'=w_0. Observe

    Y=PX_t+epsilon Z_m,
    k_epsilon(z)=c_(m,beta) epsilon^(-m)<z/epsilon>^(-beta),
    beta>m, 0<epsilon<=epsilon_*.

Here Z_m is independent of the complete physical law. Define

    Phi_sigma(epsilon)=epsilon                 if sigma<1,
                      epsilon log(1/epsilon)   if sigma=1,
                      epsilon^(2/(1+sigma))    if sigma>1.

Keep a fixed positive elapsed-time buffer and finite actual second
velocity moments. There is a structural c>0 such that at EVERY output,

    Cov(PV_t | Y=y)>=c Phi_sigma(epsilon) Id_m.       (PPC1)

The same conclusion holds separately under each ORIGINAL immutable
birth color. Constants may depend on D,m,sigma,lambda,Lambda,beta and the
fixed buffer, but not on output, row derivatives, or original color mass.

For the current theorem, let I in {0,1} be original and birth-measurable.
At the genuine birth, V has eta_D=g_D^2/int g_D^2 independently of
(I,X_0), and PX_0 is in one fixed compact set. Assume

    p_*>=3, beta+p_*<D+2sigma,                     (PPC2)

Here p_* is one prescribed finite moment exponent.

Write E_y for conditioning on Y, vbar=E_y(PV), A=PV-vbar,
Sigma=E_y[A tensor A], p=E_yI, and use the actual affine fit

    b=Sigma^(-1)E_y[(I-p)A],
    F=p+b dot A, e=I-F,
    R_y=E_y e^2, R=int m_epsilon(y)R_y dy,
    T=2 int m_epsilon E_y[e A tensor A]:grad_y b dy.

Then

    2 int m_epsilon |E_y[e A tensor A]:grad_y b|dy
        <= C epsilon^(-1-3beta/p_*) Phi_sigma(epsilon)^(-1) R.  (PPC3)

On the ordinary conservative physical strip its complete ledger gives

    -dR/dt <= [2C_L+C epsilon^(-1-3beta/p_*)/Phi_sigma(epsilon)]R-J/2,
    J=E[b(Y)^T P Gamma_Q(V) P^T b(Y)].                (PPC4)

The width is fixed in PPC4. Changing it or adding an external population
source adds the actual corresponding terms; none is included for free.

The factor in PPC3 is epsilon^(-2-3beta/p_*) below sigma=1,
epsilon^(-2-3beta/p_*)/log(1/epsilon) at sigma=1, and
epsilon^(-1-3beta/p_*-2/(1+sigma)) above sigma=1. In particular it is not a
tight vanishing-noise clock.

## 2. Why the covariance proof survives partial observation

Here the complete KCS26/MAL26 argument is transferred explicitly. It is
not an application of those statements to a purported projected natural
row. Fix a full physical mark threshold r<=1/4 and a window h with

    h r^(-sigma)<=c_t, h r/epsilon<=c_t.             (PPC5)

The FULL D-dimensional no->r semigroup is the actual small-mark process
killed at the complete state-dependent large-mark rate. KCS3--11 give
that rate comparable to r^(-sigma), small canonical drift O(r^(2-sigma)),
and all fixed finite moments for the velocity displacement divided by r.
They use the original increment evenness; they never assert Q is even.

For a small suffix starting at (X,u) with age a<=h,

    |P(X_end-X-au)|<=|X_end-X-au|<=ar M_a^*,
    |P(V_end-u)|<=r M_a^*.

The m-dimensional Student comparison is
k_epsilon(z-delta)<=C k_epsilon(z)(1+|delta|/epsilon)^beta.
Thus all killed-small suffix upper likelihood bounds and the good-suffix
lower bounds in KCS11 hold with baseline

    k_epsilon(y-PX-aPu).

Only these relative translation estimates were used; no integration in
all D spatial coordinates was needed.

### 2.1 Full receiving-tail spread

For an actual parent (X,v) and last->r mark, its complete receiving
baseline on u in R^D is

    rho(u)=q(t,X,v,u-v) g_D(u)/g_D(v)
           |u-v|^(-D-sigma) 1_(|u-v|>r)
           k_epsilon(y-PX-aPu).

For each u outside the hole, take the same full ball
B_(r/4)(u+(r/2)(u-v)/|u-v|). It lies outside the hole. On this ball the
ground, radial Levy density, and observation likelihood are comparable
to their values at u; the q comparison uses only lambda and Lambda.
The observation part is valid because

    a|P(u'-u)|/epsilon<=3ar/(4epsilon)<=3c_t/4.

For xi in R^m, the affine function is xi dot Pu-b_0. Its full-ball
averaged square is at least c r^(D+2)|P^T xi|^2. Since PP^T=Id_m,
|P^Txi|=|xi|. Reversing the two ball integrals as in KCS14 gives

    int rho(u)(xi dot Pu-b_0)^2du
                   >=c r^2|xi|^2 int rho(u)du.       (PPC6)

Every receiving velocity remains in the integral. On the good suffix,
use the NONNEGATIVE lower bound

    (xi dot PV_end-b_0)^2
       >= (|xi dot Pu-b_0|-delta r|xi|)_+^2

before inserting likelihood/killing lower bounds. Then
(|z|-e)_+^2>=z^2/2-e^2 and a sufficiently small fixed delta preserve
PPC6. The complete last-large component consequently obeys

    L_big,r(y;xi,b_0)>=c r^2|xi|^2 m_big,r(y),
    m_big,r<=C L/(r^2|xi|^2)                        (PPC7)

for xi!=0, where L is the FULL output-weighted affine square at this
same center b_0. The actual parent before the last mark is unchanged.

### 2.2 Annular events and the common affine loss

On the genuine one-annular-mark event E_r of MAL Section 3, full prefix
and suffix displacements imply
|P X_t-(P X_(t-h)+hPV_(t-h))|<=Chr<=Cc_t epsilon.
The initial full velocity, however large, cancels exactly from that
identity. The full D-dimensional radial annulus satisfies

    int_(r<|w|<2r) (xi dot P(v+w)-b_0)^2 nu_D(dw)
                         >=c r^(2-sigma)|xi|^2.

The reflection cancellation is in the reference annulus; q is first
bounded from below. Applying the nonnegative good-suffix square as above
therefore yields

    L_r(y;xi,b_0)>=c h r^(2-sigma)|xi|^2 m_0,r(y).   (PPC8)

This is a submeasure of the full D-dimensional law from its SAME parent
at t-h. No law in dimension m is constructed.

Choose r_j=8^j epsilon^(1/(1+sigma)) up to one fixed small r_*, and
h_j=c_t epsilon/r_j. The actual events E_j are disjoint for the same
reason as MAL: the later larger mark would be a second >r_j mark in
the longer window. Hence sum_j L_j<=L. Using PPC7 for each missing
large component with the SAME b_0 gives

    (1+Cepsilon sum_j r_j^(-1-sigma))L
       >=c epsilon |xi|^2 m_epsilon sum_j r_j^(1-sigma).

The left coefficient is bounded and the right sum is comparable to
Phi_sigma(epsilon). Minimize in b_0 and divide by the strictly positive
output density to prove PPC1. All full-D events and their law identity
have been retained. The proof is homogeneous in initial mass, so it
applies separately to every nonzero original color without division of
an aggregate error by a rare-color mass.

## 3. Conditional high moments with observed dimension m

Normalize either nonzero original color to a probability. NML gives
uniform full path moments S=1+sup_{s<=H}|V_s| of every order p<D+2sigma,
independently of its initial spatial coordinate and normalized color.
The projected compact birth and x'=PV imply <PX_t><=C S.

Choose one R_0 so that both normalized colors have at least half their
projected spatial mass in B_(R_0), uniformly on the finite horizon. The
scale-one Student inequalities are

    k_epsilon(y-x)<=C epsilon^(-m)<x>^beta<y>^(-beta),
    inf_(|x|<=R_0) k_epsilon(y-x)
                 >=c epsilon^(beta-m)<y>^(-beta).

Thus for either normalized color i and every output,

    E_i[<PV_t>^(p_*) |Y=y]
      <=C epsilon^(-beta) E_i[<PV_t>^(p_*)<PX_t>^beta]
      <=C epsilon^(-beta).

Conditional Lyapunov then improves the third-moment cost to

    E_i[<PV_t>^3 |Y=y]<=C epsilon^(-3beta/p_*)=:L_epsilon. (PPC9)

The first inequality uses PPC2. The process dimension in NML is D; the density integrability
condition is beta>m. There is no assertion that the projected velocity
has the lower-dimensional natural receiver. Its actual receiver is the
pushforward of eta_D, and all its moments above are proved on the FULL
path. This avoids the incorrect identification warned against in NML.

The same proof yields every conditional p-th projected velocity moment
when beta+p<D+2sigma. The pressure uses the resulting third moment. The conditional color means
are O(L_epsilon^(1/3)), covariances O(L_epsilon^(2/3)), and centered
third moments O(L_epsilon), uniformly over all outputs.

## 4. Binary pressure and the exact score contraction

The following algebra is also the content of this window's OCL27,
here reconstructed for the actual projected variables. Let

    r=p(1-p), Delta=vbar_1-vbar_0,
    W=(1-p)Sigma_0+pSigma_1,
    tau=(1+r Delta^T W^(-1)Delta)^(-1).

PPC1 gives W>=kappa Id_m with kappa=cPhi_sigma(epsilon). The exact
identities are

    Sigma=W+r Delta tensor Delta,
    b=r tau W^(-1)Delta,
    R_y=r tau,
    e=tau(I-p)-b dot a_I, a_I=PV-vbar_I,
    R_y=r tau^2+b^T Wb.

In particular |b|<=sqrt(R_y/kappa). The pressure tensor H=E_y[e A tensor A]
has the exact split

    H=tau r[ Sigma_1-Sigma_0+(1-2p)Delta tensor Delta ]
                                  -E_y[(b dot a_I)A tensor A].

PPC9 and conditional Holder imply

    |H|<=C[R_y L_epsilon^(2/3)+sqrt(R_y/kappa)L_epsilon]. (PPC10)

This uses a third moment, not the fourth moment of a separately squared
pressure error. It is not the invalid generic M_e<=C R estimate.

Differentiating only the observation kernel, the current affine normal
equations give the exact ARS score identity

    partial_j b=Sigma^(-1)E_y[e A s_j],
    s_j=partial_j log k_epsilon(y-PX)-E_y partial_j log k_epsilon(y-PX).

Bessel's inequality for projection onto span(1,PV) gives

    sum_j(partial_j b)^T Sigma(partial_j b)
                            <=C epsilon^(-2)R_y.    (PPC11)

Pairing PPC10 and PPC11 in that SAME covariance metric gives

    |H:grad b|<=C epsilon^(-1){
         kappa^(-1/2)L_epsilon^(2/3)R_y^(3/2)
                              +kappa^(-1)L_epsilon R_y}.

Since R_y<=1/4, L_epsilon>=1 and kappa<=1 after reducing epsilon_*,
the second term bounds the first up to a fixed factor. Integration
proves PPC3. This also proves absolute integrability of the displayed
joint contraction; there is no undefined signed cancellation.

## 5. Complete physical ledger and the actual source

The physical differentiation of k_epsilon(y-PX_t) uses exactly x'=PV.
Its contraction with the current affine predictor therefore leaves
the same projected residual pressure T. The optimizer derivatives
vanish by E_y e=E_y(e PV)=0. Hidden coordinates produce no additional
spatial term because the observation is independent of them.

The full natural sector inequality applies in every fixed full vector
direction. Apply it to P^T b:

    |b dot P L_QV|^2<=C_L b^T P Gamma_Q(V)P^T b.

For immutable I there is no physical label work. The exact reverse
collision is

    C_I=2E[e b dot P L_QV]-J<=2C_L R-J/2.

Combining this with -R'=T+C_I proves PPC4. Actual full-D moments and
PPC1 justify fixed-parameter cutoff removal exactly as in ZAF; projected
velocities are bounded by full velocities, so no new integrability is
needed. The actual natural reset is included in Q once.

At a genuine product birth, PV is independent of (I,PX,Y), giving b=0
and affine risk equal to the raw projected-position Brier risk. If an
additional declared source (B-nu)/h is used, its current optimizer gives

    [R_nu-R_B-E_B(F_nu-F_B)^2]/h.

This is the full same-observation refit identity. B remains the actual
declared parent law; neither projection nor PPC3 replaces it by nu.

## 6. Fixed-dimensional lift and the precise remaining interface

For any fixed original dimension m and sigma, choose beta>m, one
finite p_*>=3, and then ONE integer D>=m with D+2sigma>beta+p_*. NML16--18 gives an exact lift of the
original target equation to that fixed D, with adjusted fixed ellipticity
constants and unchanged Euclidean restriction. Rebuild the complete
D-dimensional natural construction. PPC1--4 then apply to its partial
observation whenever the specified original-color birth conditions hold.

For every fixed eta>0, take p_* sufficiently large that 3beta/p_*<=eta
and then fix D accordingly. Thus the additional moment loss can be at
most epsilon^(-eta), while Phi_sigma and epsilon^(-1) remain. No dimension
or moment exponent varies with the noise or native defect.

This does remove OCL's sigma>3/2 restriction for this actual projected
observable. OCL's statement that a FULL-position observation in the lifted
dimension does not remove that gate remains correct: beta>D would then
restore the obstruction. The observation is explicitly different here.

It remains necessary to prove that a target-facing native decoder,
its original birth/time weights, and its fine/coarse faces are available
for this partial observation. A decoder depending on all D coordinates
cannot silently be replaced by a function of PX. Nor can one project
a previously chosen low-dimensional ground-transformed law for free.
Those are exact interfaces for further work, not premises proved here.

Even if that interface is supplied, PPC4 has a polynomial inverse-width
clock and exponential Gronwall cost on a fixed physical strip. PFF's
logarithmic fine-risk estimate does not absorb that cost on a polynomial
noise window. A paid joint observation/pressure estimate, a compatible
nonvanishing coarse observation, and any actual external source remain.
No complete Holder estimate or fixed-tuple counterexample follows.

## Sources and proof provenance

Complete sources read before this derivation:

- KCS26 v2, `0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9`: full-D killed
  small process, last-large decomposition and exterior-hole proof.
- MAL26 v2, `339fb2fb8f461747a991a78c011f0af2b1660066`: disjoint
  annuli and SAME-loss remainder absorption. Those mechanisms are inherited.
- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`: full path
  moment range and exact fixed-dimensional target lift.
- ZAF26 v2, `d2c5c15fb8a85feff665ae64adb598835bb55ad9`, ARS26 v2,
  `1d6a1b228045c2575974a15936762c43e79e1c7d`, and NRC26 v1,
  `985fd15e9f4a02040eba2fe1c1e194ef4d24a899`: full ordinary affine
  ledger, directional collision sector, score and literal source identities.
- OCL27 v1, `7417a4a8ebde2ba4b9e402d8b987d89401b688bc`: this window's
  separate worker derivation of the binary third-moment pressure argument,
  fully reconstructed in Section 4 rather than assumed from a summary.

Root proposed partial observation after seeing that OCL's full-position
tail threshold grows with dimension. The new point is the explicit
projection-covariance proof and separate observed/ambient moment thresholds;
the underlying covariance and binary-regression techniques are credited.
The audit_pressure worker suggested first obtaining a higher conditional
moment and then applying Lyapunov to reduce the third-moment width loss;
that refinement is included explicitly in PPC9.
No novelty or formal-verification claim is made.
