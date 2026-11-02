# Source-paid spatial information and a full-row fixed-readout reduction

Date: 2 November 2026. Author: `/root/covariance_tests`.
Status: complete auxiliary candidate; independent audit requested.
The spatial reduction itself was already present qualitatively in DSC/SAC
and quantitatively with an original-profile predictor in SPR. The advances
here are the intrinsic L-based conditional-posterior rate, its entropy
version, and the full-row reduction with the ORIGINAL noisy readout retained.
No spatial transport derivative or positive communication is proved.

Dependencies: CRP, `physical_common_receiving_posterior_trace.md`, frozen
`cbd4848fdb39c43531bd92e4050d6742d4954710`; MSC frozen
`5e68823e63cdee49a64cba532cc6e4f088ea1341`; OPH frozen
`2a73152fa7d1b53d4d2d223ab60c6dea054f5cd7`; and FWT frozen
`222529982efb7fa8a078b84495e20910e331bf1f`.

## SPI1. Actual spatial and phase posteriors

Use the ONE selected law and CRP's common ordinary/receiving trace gamma.
Let

    m(t,x)=E[I|X_t=x],
    r_X(t)=E m(t,X_t)(1-m(t,X_t)),
    r_Z(t)=E B_t(1-B_t),
    H_X(t)=E h2(m(t,X_t)),
    H_Z(t)=E h2(B_t).

Joint Borel versions are chosen on ordinary time-position occupation.
Here B_t is BQC's ACTUAL deterministic-time state posterior. Gamma(t,Z_t)
equals it for dt dP, which is sufficient in every time integral below;
no extra perfection of gamma at each isolated ordinary time is claimed.
Write r_0=r_Z(0), H_0=H_Z(0), L=r_Z(T)-r_0 and
L_Sh=H_Z(T)-H_0. Assume the structural velocity moment

    sup_(0<=t<=T) E|V_t|^beta<=K_beta

for some beta>0. MRP supplies such a fixed beta<min(1,sigma); the argument
here only uses the displayed moment. Put n=d+sigma and

    a=beta/(d+sigma+beta).

CRP supplies genuine physical receiver functions and the exact bounds

    int dt mu_t(dx,dv) int k nu |gamma(t,x,v')-gamma(t,x,v)|^2<=L,
    int dt mu_t(dx,dv) int k nu KL(gamma(t,x,v)||gamma(t,x,v'))<=L_Sh,

where v'=v+w. These are physical-jump costs, with any other information
loss left as unused nonnegative budget.

## SPI2. Quadratic spatial risk: no square-root loss for the actual posterior

For R>=1 let J_R=1_(|V|<=R), and let m_R(t,x)=E[I|X_t=x,J_R=1],
extended by any value in [0,1] if that conditioning has zero mass. Define
the receiving-ball mean

    q(t,x)=|B1|^(-1) int_(B1) gamma(t,x,u)du.

It is legal for dt mu_t^X-almost every (t,x) by CRP14. For |v|<=R and
u in B1, the original kernel is at least lambda(1+R)^(-n). Jensen in u
therefore gives

    D_2(t)>=c_R int_(|v|<=R) |gamma(t,x,v)-q(t,x)|^2 mu_t(dx,dv),
    c_R=lambda |B1|(1+R)^(-n),                        (SPI2.1)

where int_0^T D_2(t)dt<=L. At fixed (t,x), the constant m_R minimizes
the inner squared error. Conditional variance decomposition then yields

    E[J_R m_R(X)(1-m_R(X))]
       <=r_Z(t)+c_R^(-1)D_2(t).

As a comparison estimator of I given X, m_R gives

    r_X(t)<=E|I-m_R(X_t)|^2
       <=r_Z(t)+c_R^(-1)D_2(t)+P(|V_t|>R).           (SPI2.2)

The tail term is at most K_beta R^(-beta). Since r_Z is nondecreasing
and r_Z(t)<=r_0+L, integration proves

    int_0^T r_X(t)dt
       <=T r_0+C[(1+R)^n L+R^(-beta)].              (SPI2.3)

Constants absorb the fixed horizon, moment and ellipticity parameters.
Taking R=L^(-1/(n+beta)), and using a limiting R when L=0, gives

    int_0^T r_X(t)dt<=T r_0+C L^a.                  (SPI2.4)

For a BINARY variable and its actual conditional mean the absolute error
is exact:

    E|I-m(t,X_t)|=2 r_X(t).                          (SPI2.5)

Thus no Cauchy--Schwarz square root is lost. For pure initial phase labels
r_0=0, the time-integrated L1 error is O(L^a). This improves the old SPR
fixed-current exponent a/2 because m is now the actual spatial posterior,
and uses intrinsic information loss L rather than only the larger original
profile terminal error eta. It does not make m a martingale.

If L=0 and r_0=0, the label is an actual binary function of (t,X_t) for
dt dP. The zero receiver energy also makes gamma equal to that same
spatial function on the receiving velocity class. This qualitative
zero-energy conclusion alone is not a communication theorem.

## SPI3. Spatial conditional entropy from the marked KL source

Let D_KL(t) be the physical KL integrand with time integral at most L_Sh.
Convexity in the receiving Bernoulli parameter gives

    D_KL(t)>=c_R int_(|v|<=R)
                         KL(gamma(t,x,v)||q(t,x)) mu_t(dx,dv).

For the inner conditional velocity law, the exact Bernoulli decomposition is

    E[KL(gamma||q)|X,J_R=1]
      =KL(m_R||q)+h2(m_R)-E[h2(gamma)|X,J_R=1].       (SPI3.1)

Its first term is nonnegative. Add the binary truncation indicator to the
conditioning data. With p_R(t)=P(|V_t|>R), the entropy chain rule gives

    H_X(t)<=H_Z(t)+c_R^(-1)D_KL(t)
                         +h2(p_R(t))+p_R(t)log 2.    (SPI3.2)

Choose R above a structural threshold so p_R<=1/2. Its last two terms
are bounded by C R^(-beta)log(eR). Monotonicity H_Z(t)<=H_0+L_Sh therefore
proves, with epsilon=L_Sh,

    int_0^T H_X(t)dt
       <=T H_0+C[(1+R)^n epsilon+R^(-beta)log(eR)].   (SPI3.3)

For small positive epsilon, take
R=[log(e/epsilon)/epsilon]^(1/(n+beta)), enlarged to that threshold.
This yields

    int_0^T H_X(t)dt
       <=T H_0+C epsilon^a[log(e/epsilon)]^(1-a).    (SPI3.4)

Zero epsilon follows by R increasing to infinity; larger bounded epsilon
is covered by enlarging C. For pure initial labels, SHC gives
epsilon<=2L log(e/L). Directly taking R=L^(-1/(n+beta)) in SPI3.3 gives
the convenient consequence

    int_0^T H_X(t)dt<=C L^a log(e/L).                (SPI3.5)

The scalar Bregman identity and its inequality remain valid with the
lower-semicontinuous KL conventions at zero and one, by bounded convex
approximation or log-sum. Finite total source cost excludes any charged
infinite configuration.

## SPI4. A full-row spatial-color reduction with the ORIGINAL readout

Fix one positive observation k_h satisfying OPH3's verified vertical
relative first/second derivative bounds. Let b_h(o)=E[I|Z_t+G_h=o] remain
the ORIGINAL noisy posterior. For a bounded latent color F define the
frozen-readout functional

    T_h[b_h;F]
      =E int k(t,Z_t,w) {2F Delta_w P_h b_h(Z_t)
                            -Delta_w P_h(b_h^2)(Z_t)}nu(dw),

where P_h integrates this same independent observation noise. All small
marks use the original centered even-row convention. In particular
T_h[b_h;I] is the ordinary BCI current. The color m(t,X_t) below is
inserted WITHOUT refitting its own posterior.

Subtracting the two functionals gives exactly

    T_h[b_h;I]-T_h[b_h;m]
       =2 E[(I-m(t,X_t)) L_k P_h b_h(Z_t)].           (SPI4.1)

Boundedness and the vertical second derivative estimate imply
|L_k P_h b_h|<=C Lambda/h by the full stable split. Thus for pure labels

    int_0^T |T_h[b_h;I]-T_h[b_h;m]|dt<=C L^a/h.      (SPI4.2)

No phase density, shifted-prior ratio, receiving cutoff or radial count
appears. This differs from claiming that the actual current computed with
the refitted posterior of m has the same bound; that is a separate
comparison, available at a fixed finite annulus from SPR3.

The same argument works for a nonnegative even testing row j with structural
upper bound. Combining SPI4.2 with MSC/OPH's trace bridge gives, in the
same time-integrated convention and for pure initial labels,

    |R_h-T_h[b_h;m]|
       <=C L^a/h
          +C L[sqrt((T/h)log(e/L))+log(e/L)].         (SPI4.3)

Here T_h[b_h;m] on the right denotes its physical-time integral. On a fixed
copied rectangle epsilon<=h<=H the total error is at most

    C L^a log(H/epsilon)
      +C L[sqrt(T H log(e/L))+H log(e/L)].            (SPI4.4)

It tends to zero in the legal fixed-positive-horizon first order. The
L^a/h term has not been paid at zero copied horizon. The existing live
profile NBM/FMC endpoint argument remains separate.

## SPI5. The original profile shares the weighted receiving spatial trace

Take a FWT weight 0<=omega(t,z_post,w)<=q_t(w)<=1 and put
c_t=Lambda int q_t(w)nu(dw). CRP and the triangle inequality give

    int omega |gamma(t,x,v+w)-m(t,x)|^2 d beta
      <=2L+2 int_0^T c_t E|gamma(t,Z_t)-m(t,X_t)|^2dt
      <=2L+2 int_0^T c_t r_X(t)dt.                  (SPI5.1)

The first term uses the ACTUAL physical receiver energy. The second uses
forward compensation and conditional variance decomposition. If c_t is
uniformly bounded, SPI2.4 pays it by that bound times T r_0+C L^a.

Let F=clip U be the original sharp profile. FWT14 and CRP's receiving
identity imply

    int omega |F(t,z_post)-gamma(t,z_post)| d beta
       <=E int |U(t,Z_t)-I|dC_omega(t)=:e_U(omega).

This is the canonical clock's ACTUAL receiving trace. Since all clipped
colors are in [0,1], it follows that

    int omega |F(t,x,v+w)-m(t,x)|^2d beta
       <=2e_U(omega)+4L+4 int_0^T c_t r_X(t)dt.      (SPI5.2)

FWT gives the stated O(alpha log(e/alpha)) scale for e_U at fixed weighted
source norm, with its original overshoot term retained. Thus the original
continuous profile, the common receiving posterior and the spatial
conditional mean agree quantitatively on the full squared-readout source.
This uses one finite weighted clock and no annular summation.

## SPI6. The remaining spatial transport obligation is explicit

The unpaid canonical-source current can now be reduced, on every fixed
positive copied rectangle, to a spatial color m(t,x) with the original noisy
readout. The full stable floor pays velocity information; the actual binary
conditional mean avoids a square-root loss; and U has the compatible
weighted receiving trace needed to keep the sharp-family microscopy.

No temporal or spatial derivative of m has been established. Its covariance
with the original coefficient after observation can persist even though a
physical velocity jump leaves its x argument unchanged. FFC is compatible
with these statements and shows why fixed-scale spatial-color reduction
alone does not pay the observation/transport face.

The next concrete task is an actual kinetic estimate of T_h[b_h;m] combined
with the true time and copied-horizon faces, for the normalized two-anchor
family. Replacing it by zero, declaring m a forward martingale, or dropping
those faces would undo the distinctions preserved by this note.
