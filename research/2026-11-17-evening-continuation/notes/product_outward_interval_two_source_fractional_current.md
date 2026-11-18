# The complete unequal-two-source interval current on the shifted outward row

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **OIC28**, version 1.
Status: exact full-mark two-source theorem, including arbitrary positive priors. It retains the actual optimizer kink terms. The general-population extension is not proved.

## 1. One actual interval-risk experiment

Let 3delta/2<ell<2delta. There are two phase sources z0,z1 of masses
m0,m1>0. Their disjoint endpoint coordinates are respectively
(a0,0) and (0,a1), with

    0<a_i<=delta, L=a0+a1-ell>0.

In particular a_i>ell-delta>delta/2. For a fixed positive Gaussian
covariance Gamma, minimize the actual interval loss

    B(Y)=inf_{c0+c1=ell, ell-delta<=c_i<=delta}
       sum_(j=0,1) m_j g_Gamma(Y-z_j)
                         [(u0(z_j)-c0)_+ +(u1(z_j)-c1)_+].

Write p_i(Y)=m_i g_Gamma(Y-z_i). If p_i is the smaller weight, the
optimizer charges that source the excess L and charges the dominant
source zero. Hence

    B(Y)=L min(p0(Y),p1(Y)), E=int B=L Z,
    Z=int min(p0,p1).                                  (OIC1)

Let H_i={p_i<=p_j} be the actual minority half-space and put

    c_i=P_(Y~N(z_i,Gamma))(Y in H_i).

Then Z=m0 c0+m1 c1. The genuine optimizer subgradient in its own
coordinate equals 1 at a minority source, while at the dominant
source's kink its KKT value is p_j/p_i. Thus the backprojected
source label derivative is exactly

    t_i=c_i+(m_j/m_i)c_j=Z/m_i,
    c_i<=t_i<=1.                                      (OIC2)

There is no replacement of the kink derivative by zero or one.
The last bound uses Z<=m_i.

For a physical mark w, shift source i by plus or minus L_v w, where
L_v is the physical velocity injection in the current free chart.
Let c_i^plus,c_i^minus be the Gaussian probabilities of the SAME
old minority half-space at those two receiving centers.

If the own receiving amplitude is a_i+e, its contribution against
the actual old optimizer is exactly

    G(c',e)=c'(L+e)_+ +(1-c') e_+.                     (OIC3)

Other-coordinate arrivals have nonnegative loss and can be kept or
omitted favorably. OIC3 is a full Gaussian-output integral, not a
newly optimized receiver experiment.

## 2. Exact shifted-field row convention

Suppose the bounded hinges arise from nonnegative shifted raw fields

    g0=W+B, g1=1-W+B, u_i=(delta-g_i)_+,

with an original common even comparison row k(z,w) in [lambda,Lambda]
such that (T+L_k)g_i<=0. The actual auxiliary row at an active source
is the sharp outward selector

    q=qlo when delta_w^2 g_i>=0,
    q=qhi when delta_w^2 g_i<0,

where

    0<qlo<=lambda/2, qhi>=Lambda.                      (OIC4)

This is the sourcewise algebra of the shifted-field selector. A
legitimate continuous selector may be used with its declared error
kept; at fixed positive observation floor that error is removed only
after the classical limit. Existence of that full law is a separate
requirement, not asserted by this two-source lemma.

Let e_plus=u_i(receiver+)-a_i and e_minus=u_i(receiver-)-a_i, and
D=e_plus+e_minus. The hinge identity gives

    delta^2 g_i=-D+R_i, R_i>=0.

If R_i>0, at least one receiving u_i is zero. Since a_i>delta/2 and
every receiving u_i<=delta, this forces D<0. Thus:

* If D>0, R_i=0 and the actual row is qhi.
* If D<=0, the actual row is qlo.
* In the second case the original-k term k t_i R_i is favorable.

Consequently the exact complete physical-plus-live current at source i
is bounded below, mark by mark, by

    (m_i/2){q[G(c_i^plus,e_plus)+G(c_i^minus,e_minus)
                         -2c_i L]-k_i(w)t_i D},        (OIC5)

with the row selected by the sign of D as just stated. The favorable
original superdrift and original-k hinge remainder are retained in
the derivation and dropped only in this lower bound. The coefficient
k_i(w) is the genuine original row at that source, not substituted
for q.

## 3. The exact scalar minimization in both sign regions

Normalize x=e_plus/L and y=e_minus/L, and set

    g(c,x)=c(1+x)_+ +(1-c)x_+.

For every real x,

    g(c,x)>=c+x,                                      (OIC6)

because its slope lies between 0 and 1 and its value at zero is c.

### Positive sum

When x+y>=0, q=qhi and k_i t_i<=Lambda<=qhi. By OIC6,

    qhi[g(c_plus,x)+g(c_minus,y)-2c_i]
                                  -k_i t_i(x+y)
       >=qhi(c_plus+c_minus-2c_i).

Equality is possible at x=y=0. This is the exact unconstrained
minimum on the positive-sum half-plane. In particular, opposite
receiver increments cannot erase the true optimizer kink cost.

### Nonpositive sum

Put b_i=k_i t_i/qlo. If 0<=b_i<=1, each independent convex
minimization of g(c,x)-b_i x is attained at x=0 or x=-1 and has
value min(c,b_i). Both minimizers have nonpositive sum. If b_i>=1,
OIC6 instead shows that the constrained minimum on x+y<=0 is
attained at x=y=0. Therefore the exact formula in either case is

    qlo[min(c_plus,b_i)+min(c_minus,b_i)-2c_i].        (OIC7)

The true amplitude bounds only restrict the minimization further,
so these are valid lower bounds for all actual receivers.

By OIC2 and OIC4,

    b_i>=2c_i.                                       (OIC8)

This uniform ratio is the point supplied by the outward sign row.
It does not require balanced source priors.

## 4. Every mark at a minority-side source is favorable

Write the signed Gaussian distance of source i from its minority
half-space boundary as d_i, so c_i=Phi(-d_i). Let the unit normal
in whitened phase coordinates be n, and write

    bvec=L_v^T Gamma^(-1/2)n.

Up to the irrelevant choice of signs,

    c_i^plus=Phi(-d_i+bvec.w),
    c_i^minus=Phi(-d_i-bvec.w).

If d_i>=0, equivalently c_i<=1/2, then

    c_i^plus+c_i^minus>=2c_i.

Combining this with OIC8 shows

    min(c_i^plus,b_i)+min(c_i^minus,b_i)>=2c_i.

Indeed, if clipping occurs then the clipped term alone is at least
2c_i; otherwise this is the preceding Gaussian paired inequality.
Thus OIC5 is nonnegative at EVERY physical mark for such a source,
regardless of which of the two row branches is used.

More quantitatively, let

    K_d(t)=min(Phi(-d+t),2Phi(-d))
                      +Phi(-d-t)-2Phi(-d), t>=0.

It is nonnegative for d>=0. Both row branches in OIC5 are bounded
below by qlo L K_(d_i)(|bvec.w|).

For d sufficiently large and t=theta/d, theta in [1/4,1/2], the
Gaussian tail ratios converge uniformly to exp(plus or minus theta).
No clipping occurs on that fixed interval. Consequently

    int K_d(|bvec.w|)nu(dw)
                    >=c_(dvel,sigma) Phi(-d)|bvec|^sigma d^sigma
                                                               (OIC9)

for all sufficiently large d. This is a complete full-mark estimate;
all complementary marks are nonnegative and are not thrown away
without a sign. The constant is independent of the priors and d.

## 5. Majority-side sources have only a width cost

If d_i<0, then c_i>1/2, and OIC8 gives b_i>1. Thus the clipping in
OIC7 is inactive. The paired Gaussian difference is nonpositive,
so both row branches are bounded below by

    qhi L(c_i^plus+c_i^minus-2c_i).

Uniform boundedness of the second derivative of Phi, together with
its bounded range, gives

    int |c_i^plus+c_i^minus-2c_i|nu(dw)
                                        <=C_sigma |bvec|^sigma.

Since c_i>=1/2 and |bvec|<=kappa, where

    kappa=||Gamma^(-1/2)L_v||_op,

this is at most C_sigma kappa^sigma c_i. Sources with bounded
nonnegative d_i can also be included in this harmless width term.

Combining the two cases proves

    J >=c L sum_i m_i c_i |bvec|^sigma (d_i)_+^sigma
                                  -C kappa^sigma E,  (OIC10)

with positive constants depending only on sigma, the velocity
dimension, qlo, qhi, lambda and Lambda. All original mark coefficients
may depend on w within their declared bounds.

## 6. The complete Gaussian source-score moment

The actual positive loss-weighted source/output measure is

    omega_i(dY)=L m_i g_Gamma(Y-z_i) 1_(H_i)(Y)dY.

Its total mass is E. Define

    M_sigma=sum_i int
       |L_v^T Gamma^(-1)(Y-z_i)|^sigma omega_i(dY).

In whitened Gaussian coordinates, decompose the physical score into
its component along the half-space normal and an independent
orthogonal Gaussian component. The elementary one-dimensional
Gaussian tail moment estimate gives

    M_sigma <=C kappa^sigma E
       +C L sum_i m_i c_i |bvec|^sigma(d_i)_+^sigma.   (OIC11)

This includes bvec=0; the whole score is then a width-scale moment.
It is valid for every 0<sigma<2 and arbitrary positive priors.

Equations OIC10--11 prove the desired COMPLETE two-source estimate

    J >=c_* M_sigma-C_* kappa^sigma E.                (OIC12)

There is no low-amplitude or unpaired receiving error in OIC12 for
this two-source experiment. Its constants do not depend on the
prior imbalance, Gaussian floor, source separation, or the excess L.

## 7. Scope and next obligation

The theorem concerns the full actual interval optimizer, its KKT
subgradients, and one physical source population supported on TWO
endpoint labels. It does not apply to the min of squared features;
ZLC's supporting functional has different gradients and lacks the
positive-e kink term in OIC3.

An evolving native population generally has many endpoint heights.
One must prove a compatible KKT/quantile decomposition or a direct
general-population current estimate before using OIC12 along a whole
strip. A pairwise decomposition whose weights or thresholds are
silently refit at receivers would be invalid.

The fixed lower-row condition qlo<=lambda/2 and upper-row condition
qhi>=Lambda are sufficient for this theorem; no alpha-dependent
degeneration is needed. The actual global shifted selector, original
comparison inequality, smoothing error and true stopping convention
must still be declared and justified when applying it.

Provenance: IKT28 v1, 0a198ac6b3e9c6d9287ebe4e779022cd0bef0828, supplies
the actual optimizer/KKT framework; receiving_exit independently
derived OIC1--3. The sign-split constrained minimization, arbitrary-prior
full-mark reserve and its actual shifted-field-row scope are derived
here. The full Gaussian source moment comparison is also reconstructed
above.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
