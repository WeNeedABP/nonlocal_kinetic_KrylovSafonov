# The smooth contact decoder still fails the global native source

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **SCF35-challenge**.
Status: **written exact source exclusion; independent audit requested**.

This applies the explicit off-carrier characteristic from DSC35 to
the genuine-contact fields of SCE35 and its strict-gap extension SNC35.
It turns their previously stated lack of a global original source
hypothesis into a quantitative impossibility for these specific fields.
It is not a general exclusion of all encodings or a target resolution.

Exact inputs:

* DSC35, `communication_decoder_global_source_clock_failure.md`,
  `1680dbf9ef9f46b640be81326931a421b8f676c1`;
* SCE35, `challenge_smooth_contact_embedding_of_two_dimensional_decoder.md`,
  `97f0597103c6fe766f2757bd6a01f643a15a941e`;
* SNC35, `challenge_strict_noncontact_caps_and_minimum_variance.md`,
  `a41c7a0512074cbad2e149b703d8aaf1fd68ce36`.

## 1. The full velocity bound is independent of the contact-band width

Write C_i for either SCE's B_i or SNC's modified B_tilde_i. Both have

    1-C q_f r^2<=C_i<=1,      |grad_v C_i|<=C q_f r.

The latter bound is uniform in the contact smoothing width eta, even
though second derivatives inside a contact band can be large. Keep
the same chi=(1+g_N)/2 and c_prod=exp(-1/2), and define

    G0=(c_prod/C_1)^(1-chi) C_0^chi,       G1=c_prod/G0.

The exact logarithmic derivative is

    grad_v log G0
      =(grad_v chi) log(C_0 C_1/c_prod)
            +chi grad_v log C_0-(1-chi)grad_v log C_1.

DSC's decoder has velocity Lipschitz constant at most C/(r rho), and
all cap values have a fixed positive lower bound. Hence both modified
fields have

    sup |grad_v G_i|<=C[(r rho)^(-1)+q_f r]
                         <=C(r rho)^(-1)=:D_N.     (F1)

This estimate includes the complete velocity exterior and all times.
For sigma<1 and every original row bounded above by Lambda nu, absolute
first-difference integration, split at |w|=1/D_N, gives

    |L_k G_i|<=C_(d,sigma,Lambda) D_N^sigma.          (F2)

No receiver symmetry or coefficient continuity is used in F2.

## 2. A fixed drop along a literal interior ballistic characteristic

Choose an interior mesh time t_j and put

    v=r a_1,        x(t)=r a_1(t-t_j),
    t_-=t_j-2omega,       t_+=t_j+2omega.

This stays strictly inside the fixed original source box for large N.
DSC's direct priority-plane calculation gives chi=1 at t_- and chi=0
at t_+. Its old-cell coordinates are y=a_1,z=-a_1, and its new-cell
coordinates are y=a_1,z=0; the higher-priority clean bumps are absent.
Thus the actual modified field satisfies

    G0(t_-)=C_0(t_-)>=1-C q_f r^2,
    G0(t_+)=c_prod/C_1(t_+)<=c_prod+C q_f r^2.

Its loss along this same characteristic is at least

    G0(t_-)-G0(t_+) >= 1-c_prod-C q_f r^2.           (F3)

The temporal interpolation of the caps does not affect this conclusion:
their entire amplitude is O(q_f r^2) at every phase and time.

## 3. Every putative original source must diverge

Suppose an admissible measurable original row k and a nonnegative birth
term B made

    (Y+L_k)G0>=B-e_N

hold on the original source region, pointwise or almost everywhere.
Dropping B and using F2 yields YG0>=-e_N-C D_N^sigma a.e. The material
derivative is continuous, so this constant lower bound extends to all
interior source points. This avoids evaluating a merely measurable
coefficient representative on a singular curve.

Integrating along the displayed ballistic characteristic and using F3
forces

    e_N >= [1-c_prod-C q_f r^2]/(4omega)-C D_N^sigma. (F4)

Here r=Delta, rho=Delta^200, and omega=C_R^(-1)Delta^402. Consequently

    omega D_N^sigma<=C Delta^(402-201sigma)->0,
    q_f r^2=Delta^(33/16)->0.

For all sufficiently large N, F4 therefore implies

    e_N>=c/omega -> infinity.                       (F5)

In particular no choice of the permitted even stable-comparable row
can give these fields a native source error A alpha with a structural
A and alpha=Delta^(1/4). Adding a nonnegative native birth only makes
the inequality harder to satisfy.

SCE/SNC can have small expected source action and small full receiving
resources along their actual contact laws while F5 holds elsewhere in
the same classical source box. The contact-band modification and even
minimum-variance contact selection do not repair this global defect.
Any proposed continuation toward the full theorem must use a consequence
of the genuine global source law beyond those actual-law resource
summaries. The estimate is specific to the stated decoder and cap
velocity bounds; fields with a different, much finer velocity geometry
would need a new analysis.
