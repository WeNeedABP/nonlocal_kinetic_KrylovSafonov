# Full stable dynamics retain the short-time prior-color Hessian obstruction

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary theorem with written proof, self-checked; separate review requested.

The finite-clock short-time example EHS5 extends to an actual full
infinite-activity member of the target kernel class. All small and large
jumps are retained. The source is globally bounded. This is an obstruction
to a specified energy/source-only payment of the EARLY Hessian current,
not to the complete signed entropy balance or to the target estimate.

Complete sources read: `early_noise_hessian_stein_identity_20261026.md`
(EHS, blob d800e3110d585ae88b8b35e56026d51e38ba861a),
`finite_clock_colored_entropy_balance_20261026.md` (FCE, blob
87305722832578d82b6424218b79195bf85bb924), and
`scalar_color_coding_duration_20261026.md` (SCD, blob
76ab3cacf693f5d23896b96f246996649762488e). The original target is in
`launch_message.txt`; no hypothesis there is changed.

## FSH1. Actual full-clock model and the transported observable

Fix any 0<sigma<2 and put alpha=sigma/2. Let

    nu(dq)=c_alpha q^(-1-alpha)dq,   q>0,

with positive fixed normalization. Take a Poisson random measure of
physical times r, clock sizes q, and independent standard Brownian paths
B. Its intensity is dr nu(dq) times Wiener measure. At a mark (r,q,B),
velocity jumps by c(Y_(r-)) B_q. Between and across marks, dY=V dr. Here
c is a smooth, bounded, globally Lipschitz function with

    0<c_min<=c(y)<=c_max<infinity.

Compensate the marks with q<=1 and interlace those with q>1. The small-q
second-moment integral is finite because

    integral_0^1 E B_q^2 nu(dq)=integral_0^1 q nu(dq)<infinity.

For completeness, the small-q equation exists by elementary L2 Picard
iteration: the compensated integral is an isometry with the displayed
finite constant, and the Lipschitz constant of c bounds successive
velocity differences by a time integral of preceding position differences.
The drift dY=Vdr gives the same estimate for positions. On each bounded
time interval the successive supremum-L2 errors have a factorial bound,
so the iteration converges to an adapted cadlag V and continuous Y.
The q>1 marks have finite rate; solve between successive such times and
apply the indicated finite jump. Localizing their number and sizes permits
this interlacing on every bounded interval. No global second moment of
the large-jump part is asserted or needed. In particular Z_r=(Y_r,V_r)
converges almost surely to Z_0 as r decreases to zero.

The generator in velocity is

    L_c phi(y,v)=integral_0^infinity nu(dq)
                         E[phi(y,v+c(y) B_q)-phi(y,v)].          (FSH1.1)

Every q integrand is centered in its linear Taylor term. Gaussian
subordination, or the direct substitution q=w^2 z in the Gaussian
mixture, gives

    L_c phi(y,v)=k_sigma c(y)^sigma PV integral_R
                  [phi(y,v+w)-phi(y,v)]|w|^(-1-sigma)dw,       (FSH1.2)

with 0<k_sigma<infinity. Thus this is an ACTUAL full stable-like kernel,
increment-even, with fixed lower and upper constants
k_sigma c_min^sigma and k_sigma c_max^sigma. The map at every actual
clock event is precisely T_(y,v,q)(b)=c(y)b. All outside-annulus events
are still present in the actual law.

Take a smooth [0,1]-valued g with bounded first two derivatives, constant
outside a compact interval, and define on the entire phase space

    F(r,y,v)=g(y-rv),             0<=r<=T.                       (FSH1.3)

Its transport derivative is identically zero. Exact stable scaling gives

    L_c F(r,y,v)=c(y)^sigma r^sigma L_1 g(y-rv),
    Gamma_c(F)(r,y,v)=c(y)^sigma r^sigma Gamma_1(g)(y-rv).       (FSH1.4)

Here L_1 and Gamma_1 include the fixed k_sigma normalization. The formulas
hold at r=0 with both sides zero. A Taylor split at |w|=1 shows
||L_1 g||infinity+||Gamma_1 g||infinity<infinity. Therefore F solves

    partial_r F+v partial_y F+L_c F=-h,

with GLOBAL pointwise bounds

    |h(r,y,v)|+Gamma_c(F)(r,y,v)<=C r^sigma.                   (FSH1.5)

For every actual starting law,

    E_T=E integral_0^T Gamma_c(F)(r,Z_r)dr <=C T^(1+sigma),
    S_T=E integral_0^T |h(r,Z_r)|dr       <=C T^(1+sigma).      (FSH1.6)

The constant is independent of T<=1. This replaces EHS5's finite-clock
quadratic power by the exact full stable power; no deleted tail or
microscopic consistency error occurs.

## FSH2. The fixed-annulus early Hessian functional

Choose y_0!=y_1 with g(y_0)=0 and g(y_1)=1, and put

    P_0=(1-pi)delta_(y_0,0)+pi delta_(y_1,0),  0<pi<1/2,
    c(y)=c_0+(c_1-c_0)g(y),                 0<c_0<c_1.

These choices satisfy FSH1. At physical age r, let P_r be the conditional
law of Z_r given all ACTUAL clock times and sizes before r, with Brownian
marks and the initial binary choice averaged out. The initial choice is
independent of this clock. No future actual clock is conditioned on.

Fix a CURRENT clock annulus [epsilon,Q] with 0<epsilon<Q<infinity; this
only selects which Hessian contributions are measured. The actual
process itself uses ALL q>0. Independently let C_h be FCE2's copied stable
covariance, with 0<h_0<=h<=H<infinity. It is almost surely positive
definite, with (C_h)_yv<0. Fix 0<a_0<a_1<c_min^2/2 and average da/a.

For a current q and 0<=s<q, start with z=(y,v) drawn from P_r and a fresh
Brownian mark. Let

    Z_s^cur=(y,v+c(y)B_s),
    zeta_s=E[g(y-r(v+c(y)B_q)) | z,B_s],
    kappa=c(y)^2/2,
    O=Z_s^cur+G,    G~Normal(0,2a[C_h+(q-s)E_v]),
    p=law density of O,    m(O)=E[zeta_s|O],
    K(O)=p(O)Cov(kappa,zeta_s|O).

These are the TRUE current state and TRUE martingale color; no attached-
color replacement is made. Define

    H_s(r,P_r;C_h,a,q)=2 integral_R2 K(o) partial_vv m(o)do,

and, for a fraction theta with theta Q<=epsilon/2,

    Phi_r=E_actual_clock E_copy integral_(h_0)^H dh
           integral_(a_0)^(a_1) da/a integral_[epsilon,Q] nu(dq)
                          integral_0^(theta q) H_s(r,P_r;C_h,a,q)ds.
                                                                  (FSH2.1)

All integrals in this definition are finite. Indeed the conditional
vertical variance of the external Gaussian is at least a_0 epsilon.
Gaussian score differentiation, exactly as expanded in FSH3 below,
gives for every prior and every bounded color

    integral p |partial_vv m|<=C/(a_0 epsilon),
    |H_s|<=C c_max^2/(a_0 epsilon).                              (FSH2.2)

The bound is uniform over the copied covariance and over the actual
clock-conditioned prior, including priors with no second moment.

At r=0, zeta_s is the binary attached color g(y). EHS2's explicit binary
Gaussian calculation gives, at s=0,

    H_0=2 Delta kappa beta_v^2
                    E[m^2(1-m)^2(1-2m)]>0,                     (FSH2.3)

where Delta kappa=(c_1^2-c_0^2)/2,
Sigma=2a(C_h+qE_v), d=(y_1-y_0,0), beta_v=(Sigma^(-1)d)_v.
The expectation is positive for pi<1/2: the posterior logit w has
mixture density proportional to cosh(w/2)exp[-(w-k)^2/(2D)],
k=log(pi/(1-pi))<0, D=d^T Sigma^-1 d. The remaining factor is odd,
negative at w>0; pairing w and -w gives a positive integral. Also
beta_v!=0 because (C_h)_yv<0 and y_1!=y_0.

By continuity in s and the uniform bound (FSH2.2), the averaged limit
Phi_0/theta as theta decreases to zero is the strictly positive finite
average of q H_0. Fix a sufficiently small theta once and for all so
that

    Phi_0>0.                                                   (FSH2.4)

This theta and all annulus, copy, amplitude, initial-prior and coefficient
choices are independent of the later horizon T.

## FSH3. Continuity at initial time despite infinitely many actual jumps

The finite-clock no-previous-jump argument of EHS5 cannot be used here.
There are infinitely many actual small-clock events on every time interval.
Instead use conditional weak convergence and uniform Gaussian-score tails.

Let beta be the bounded-Lipschitz metric on probabilities, using the
bounded transport cost min(2,|z-z'|). Conditional on the actual clock,
the joint law of (Z_r,Z_0) couples P_r with P_0, since the initial choice
is independent of the clock. Consequently

    E beta(P_r,P_0)<=E min(2,|Z_r-Z_0|) ->0.                     (FSH3.1)

Right continuity at zero and bounded convergence justify the limit.
No positive-probability no-jump event or velocity moment is required.

We check that the current Hessian functional is continuous under
r_n->0 and P_n weakly converging to P_0, for fixed positive C_h,a,q,s in
the admitted range. The maps y->c(y), g(y) are continuous and bounded.
The current terminal color g(y-r_n(v+c(y)B_q)) converges to g(y)
uniformly for pre-states and Brownian marks in compact sets. The current
states and coefficients are continuous in the prestate and the Brownian
mark. Tightness and boundedness therefore imply weak convergence of the
joint hidden state, coefficient, and color laws.

Convolution with the fixed positive Gaussian gives pointwise convergence
of the four observation densities p, q_col=p E[zeta|O],
a_col=p E[kappa|O], b_col=p E[kappa zeta|O], and their first two vertical
derivatives wherever needed. Gaussian derivatives are bounded continuous
functions. Since p>0, both m=q_col/p and its derivatives converge
pointwise, as does

    2[b_col-a_col q_col/p] partial_vv(q_col/p).                 (FSH3.2)

To pass to its integral, a bound on total L1 norms alone would not
suffice. Here is the required uniform tail control. Write S_1(G),S_2(G)
for the first and second vertical derivative scores of the fixed external
Gaussian. They have all finite moments. Conditional score identities give

    p_v=p E[S_1|O],   q_col,v=p E[zeta S_1|O],
    p_vv=p E[S_2|O],  q_col,vv=p E[zeta S_2|O].

Using |zeta|<=1 and
p m_vv=q_col,vv-m p_vv-2 p_v m_v, for any observation set A,

    integral_A p |m_vv|
       <=2 E[|S_2(G)| 1_(O in A)]
                        +4 E[S_1(G)^2 1_(O in A)].             (FSH3.3)

The final term follows by conditional Cauchy--Schwarz, or pointwise from
|m_v|<=2 E[|S_1||O] and |p_v|<=p E[|S_1||O].
For A={|O|>R}, split into |Z_s^cur|>R/2 or |G|>R/2. The current hidden
states form a tight family, while G is independent of them and its
scores are integrable. The right side tends to zero uniformly in n as
R tends to infinity. Since the covariance factor in (FSH3.2) is bounded
by C p, its integral has the same tail control. On each compact observation
set, limiting p has a positive minimum and the Gaussian derivatives
converge boundedly, so dominated convergence applies there. This proves
continuity of the integral.

Finally (FSH2.2) permits bounded convergence over q,s,a,h and the copied
covariance, yielding a bounded functional Psi(r,P) continuous at (0,P_0).
Equation (FSH3.1) then implies convergence in probability of
Psi(r,P_r) to Psi(0,P_0); its uniform bound upgrades this to expectation.
Thus the ACTUAL full-clock average satisfies

    Phi_r -> Phi_0>0 as r decreases to zero.                    (FSH3.4)

There are constants T_0,c>0 such that, for every 0<T<=T_0,

    integral_0^T Phi_r dr>=c T.                                (FSH3.5)

## FSH4. Consequence and exact scope

Combining (FSH1.6) and (FSH3.5), no estimate

    positive early Hessian contribution
       <=C [E_T+S_T+sqrt(T E_T)]                               (FSH4.1)

can hold with C independent of T for this actual full stable model and
its fixed initial binary prior. The right side is O(T^(1+sigma/2)); the
left side is at least cT. The same conclusion holds for an absolute-
value or positive-part version of this early current. Fixed copy-h,
annulus and amplitude factors do not change the contradiction.

Unlike EHS5, this example uses the full infinite-activity generator and
retains all large-q events, with a globally bounded actual source.
It does NOT refute a bound containing the initial entropy edge, a bound
for the complete signed FCE current including its favorable diffusion,
a compensation using later physical ages, or the target estimate. The
starting binary color is nonconstant, and its initial entropy has not
been paid. The FCE whole-space finite-clock identity itself is NOT
silently extended to all clocks: only the well-defined fixed-annulus
Hessian functional (FSH2.1) is studied along the full actual law.

The remaining constructive route must use the retained entropy edges,
physical-time cancellations, or another solution-specific structure; an
early-current energy/source-only argument cannot be repaired merely by
restoring the missing small and large jumps.
