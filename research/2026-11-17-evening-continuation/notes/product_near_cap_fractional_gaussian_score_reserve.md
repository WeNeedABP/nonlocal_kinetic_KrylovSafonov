# A full-mark fractional Gaussian score reserve at near-cap senders

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **NFS28**, version 1.
Status: complete scalar and sourcewise current lemma. The low-amplitude sender contribution is retained explicitly; this is not a complete Gaussian propagation theorem or a solution of the target.

## 1. Exact native input and paired current

Use the one actual OHR/SFR common row on which SAC28 has been proved. Write

    ell=lambda/2, U=Lambda+lambda/2, ell<=q(z,w)<=U.

For a bounded, nonnegative hinge u with global cap delta and true box receiving value zero, SAC gives

    0<=u<=delta,
    b u=(T+L_q)u >=(ell/2) int |delta_w^2 u|nu(dw).    (NFS1)

The increasing corner contribution is retained. This is SAC's strengthened outward row, not the same-bound MBH martingale row.

Fix an integer n>=2. At a source z with u=u(z)>0, let

    x=u(z+Lw)/u, y=u(z-Lw)/u, D=x+y-2.

Here L is the current physical velocity-jump injection in the chosen free kinetic chart. For a Gaussian observation g_Gamma(Y-z), set

    A=L^T Gamma^(-1)L,
    a=L^T Gamma^(-1)(Y-z),
    b=w^T A w, xi=a.w,
    r_plus=exp(-b/2+xi), r_minus=exp(-b/2-xi).

The complete physical-plus-live power current, BEFORE multiplying by any outer first variation, is

    g n u^(n-1) b u
      +(g u^n/2) int q[
          r_plus x^n+r_minus y^n-2-nD]nu(dw).         (NFS2)

This is the exact product generator: the receiving power term, its full convex birth, and the sender tangent are all included. Applying NFS1 gives the lower bound

    (g u^n/2) int T_b(q,x,y,xi)nu(dw),

    T_b=q[e^(-b/2)(e^xi x^n+e^(-xi)y^n)-2-nD]
                                      +ell n|D|.    (NFS3)

The factor ell in NFS3 follows from the paired 1/2 convention. No original comparison coefficient is substituted for the actual q.

At a zero sender u=0, the power tangent vanishes for n>=2, and all receiving power contributions are nonnegative. Such senders can be kept as a favorable source.

## 2. An exact scalar minimum at the cap

For eta>=0 define

    h_eta(xi)=inf T_0(q,x,y,xi),
      ell<=q<=U, 0<=x,y<=1+eta.                     (NFS4)

The infimum is over a compact set. It is even in xi. At eta=0, D<=0. For fixed q put

    r=1+ell/q>1, t=|xi|.

The minimization separates into two one-variable convex minimizations. Its exact value is

    h_(0,q)(t)=2q(cosh(t)-1),                  0<=t<=log r,

    h_(0,q)(t)=q[
       n r-2+exp(-t)
       -(n-1)r^(n/(n-1))exp(-t/(n-1))],       t>=log r. (NFS5)

For t>=log r the receiver on the expensive side is
x=(r exp(-t))^(1/(n-1)), and the other receiver remains at its cap 1.
The two formulas agree at the transition.

For n>=2 the second formula is nondecreasing: its derivative is

    q[-exp(-t)+r^(n/(n-1))exp(-t/(n-1))]>=0.

Its transition value is q(r+r^(-1)-2)>0. Consequently, with

    t0=min(1,log(1+ell/U)), c0=ell t0^2,

one has the uniform bound

    h_0(t)>=c0 min(t^2,1).                           (NFS6)

The condition n>=2 is useful here. For an arbitrary real n>1, the limiting value as t tends to infinity is q[n(1+ell/q)-2], which can be negative. No claim for all n>1 is made.

## 3. A small fixed cap slack preserves the stable integral

For 0<=eta<=1 there is a constant C=C(n,ell,U) such that

    |h_eta(t)|<=C min(t^2,1),                         (NFS7)

uniformly in t. For the upper bound use x=y=1 at |t|<=1, and x=y=0 otherwise. For the small-t lower bound drop the nonnegative ell n|D| and minimize the remaining expression over unrestricted x,y>=0. The result is

    -2q(n-1)[cosh(t/(n-1))-1]>=-C t^2.

For |t|>1 use nonnegativity of the exponential terms and -2<=D<=2eta. This gives a uniform lower bound.

Compact minimization gives h_eta(t)->h_0(t) as eta decreases to zero. The integrable bound NFS7 and 0<sigma<2 imply

    I_eta=int_R h_eta(t)|t|^(-1-sigma)dt -> I_0>0.     (NFS8)

Hence there exists one fixed eta_*=eta_*(n,ell,U,sigma)>0 such that

    I_eta>=I_0/2>0 for 0<=eta<=eta_*.

This is a structural choice, independent of the Gaussian floor, the source population, and alpha. The existence proof is quantitative in the usual sense that all inputs to the one-dimensional compact minimum are explicit; no native limiting sequence enters the choice.

## 4. Gaussian damping and every physical mark

For fixed q,x,y write

    C_D=-2q-q nD+ell n|D|.

The exact identity

    T_b=exp(-b/2) T_0+(1-exp(-b/2)) C_D               (NFS9)

pays the Gaussian damping without an exponential tail loss. When x,y<=1+eta_* with eta_*<=1, C_D is uniformly bounded below. Also h_eta is uniformly bounded above by NFS7. Therefore

    T_b(q,x,y,xi)>=h_eta(xi)-C min(b,1).              (NFS10)

For b<=1 this follows directly from NFS9; for b>1 it follows from the nonnegative receiving exponential terms and the bounded-below C_D.

Let nu(dw)=|w|^(-d-sigma)dw, and define

    Psi(A)=int min(w^T A w,1)nu(dw).

The projection identity gives

    int h_eta(a.w)nu(dw)
       =c_(d,sigma)|a|^sigma I_eta,

    c_(d,sigma)=int_(R^(d-1))
                   (1+|z|^2)^(-(d+sigma)/2)dz>0.    (NFS11)

For d=1 the coefficient is 1. This identity uses the complete isotropic stable measure; q may depend arbitrarily on source and mark because it was already minimized in h_eta.

Combining NFS8--11 gives the full-mark estimate

    int T_b(q,x,y,xi)nu(dw)
             >=c_*|a|^sigma-C_*Psi(A)                (NFS12)

whenever the sender obeys

    u>=delta/(1+eta_*).                              (NFS13)

Indeed the global receiver cap then implies x,y<=1+eta_* for EVERY mark. The lower negative part in NFS12 is integrable over all marks. At a fixed classical population and Gaussian floor the usual finite-annulus identity can therefore be passed to the combined current; separate signed infinite-current subtraction is not asserted.

## 5. Exact sourcewise and positive-first-variation forms

At every sender satisfying NFS13, the complete current in NFS2 is bounded below by

    (g u^n/2)[c_*|L^T Gamma^(-1)(Y-z)|^sigma
                         -C_*Psi(L^T Gamma^(-1)L)].  (NFS14)

It is a FRACTIONAL score moment. FSC28 shows why replacing its sigma power by a positive uniform quadratic score coefficient would be false.

Suppose an actual observed coordinate is

    Q_i(Y)=int g_Gamma(Y-z)(u_i(z)/delta)^n mu(dz),

and an outer differentiable functional has nonnegative first variations beta_i(Y). Multiply NFS14 by beta_i(Y)/delta^n and integrate against the original source measure and Y. With

    N_i={z:u_i(z)>=delta/(1+eta_*)},

define

    M_near=sum_i int_(N_i) beta_i g (u_i/delta)^n
                  |L^T Gamma^(-1)(Y-z)|^sigma mu(dz)dY,
    E_near=sum_i int_(N_i) beta_i g (u_i/delta)^n mu(dz)dY.

The complete physical/live current then satisfies

    J >=(c_*/2) M_near-(C_*/2)Psi(A) E_near
                                            +J_low, (NFS15)

where J_low is the ACTUAL complete source contribution from
0<u_i<delta/(1+eta_*), including its native drift and all receiving gains.
The zero-amplitude sender contribution is nonnegative and has been omitted only in the favorable direction.

If the outer functional has degree p and Euler identity
sum_i beta_i Q_i=p E, then E_near<=p E. This prices the negative width term in NFS15, but it does not bound J_low or convert M_near into a full entropy Fisher moment.

The first variations are held at their actual current values; no output-dependent receiver field, new population, or original-bit reweighting is introduced. At a nonsmooth Bayes minimum the same statement applies first to a legitimate smooth concave approximation with positive first variations, keeping its approximation parameters fixed. Every true box receiver is included with its genuine zero feature.

## 6. Remaining obligations

This lemma is compatible with FSC28's all-mark calibration: its positive current has order |score|^sigma, exactly the scale retained here.

For propagation one still needs an actual native estimate on J_low and a comparison that uses M_near rather than silently replacing it by the full score moment. A small unweighted bad population is not by itself a small outer-power current, as PAG28 demonstrates. An adaptive covariance/Osgood argument must also retain its final physical time normalization.

The lemma uses SAC's strict absolute paired-curvature drift. MBH's same-bound martingale features supply boundedness and positive drift but do not automatically supply NFS1. Mixing these two laws would be invalid.

Provenance: SAC28 v1 supplies the actual native inequality; root proposed the cap/fractional-score direction. The scalar compact minimization, stable integral, Gaussian damping identity, and full sourcewise statement are proved above. FSC28 v1 is 4b8eaa03182ebb940a753563da674428693d82cf. PAG28 v1 is f2896742dc613e5627d6068b0c97fbc2d18d9169.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
