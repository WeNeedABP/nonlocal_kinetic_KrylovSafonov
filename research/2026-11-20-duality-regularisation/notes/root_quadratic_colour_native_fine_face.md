# Quadratic colour overlap has a sharper native fine face

Date: 20 November 2026. Author: /root.
Identifier: **QFF34**.
Status: native fine-face estimate and compatible parameter improvement for the quadratic overlap used in SDP/DPW. It does not control the physical tail or complete the target theorem.

Complete inputs read: FFD34 **73931ea9295ced3453f43d54e14657756b0ed325**, with its matching audit **98251ed18fbdd96c4eed0ff2cd562c76240fd998**; GAP34 **1d0b18639888913d2b5d41dc89ba2df8a4af8664**; and DPW34 **e9ccd673002837de9caf36ebe45a80c6c05b9b62**. The original native law, initial cohort, height budget, true exits and j-first order are unchanged.

## 1. The elementary risk bound avoids a square root

For two nonnegative receiving densities define

    M(a_0,a_1)=int a_0 a_1/(a_0+a_1),

with value zero where both vanish. Pointwise,

    0<=a_0 a_1/(a_0+a_1)<=min(a_0,a_1).            (QFF1)

Suppose a_i=g_i+b_i with g_i,b_i>=0 and g_0 g_1=0 almost everywhere. Then min(a_0,a_1)<=b_0+b_1, so

    M(a_0,a_1)<=int(b_0+b_1).                     (QFF2)

Unlike the Hellinger bound used in FFD, this is linear in the bad mass. Its two first variations are

    partial_(a0) M = [a_1/(a_0+a_1)]^2,
    partial_(a1) M = [a_0/(a_0+a_1)]^2,

both between zero and one. Consequently M is globally one-Lipschitz in the sum of the two L1 distances:

    |M(a_0,a_1)-M(c_0,c_1)|
                      <=||a_0-c_0||_1+||a_1-c_1||_1. (QFF3)

The statement extends to zero densities by continuity. In particular a positive common observation and a total-variation comparison of input populations can be used without a colour floor.

## 2. Apply the actual native height-core separation

Retain FFD's passive live cohorts nu_i(t), with own-height budget

    sum_i int H_i(t,z)nu_i(t,dz)<=A_T+o_j(1),

and GAP's global pair inequality in the declared kinetic metric d0. For m>=max(1,c0), alpha m<=1/16, the actual low-height cores

    C_i(t,m)={H_i(t,z)<=m}

have separation greater than rho_m=exp(-8m). Their total bad source mass is at most A_T/m+o_j(1).

Let the common observer noise have the kinetic stable tail estimates

    P(|N_v|>c rho)<=C h rho^(-sigma),
    P(|N_x|>(c rho)^(1+sigma))
                  <=C h^(1+sigma)rho^(-sigma(1+sigma)). (QFF4)

These hold for the deterministic stable observation of SDP and for the triangular TAF observer with fixed structural amplitude and slope exponent. For the latter, the two marginal stable intensities are respectively proportional to h and h^(1+sigma); no Gaussian-clock conditioning is asserted.

Restrict each good source core to noises of d0-size at most rho_m/4. The two resulting good output supports are disjoint. Taking

    h_m=exp(-B m),          B>8sigma+2,

QFF2 and the original full-tail estimate give

    M_(h_m)(nu_0(t),nu_1(t))
                      <=C_T/m+C exp(-c_B m)+o_j(1). (QFF5)

This concerns the original passive cohorts, not an operational conditional-mean population. It does not require an unsmoothed phase density.

## 3. The actual inverse-height power populations

Use exactly FFD's capped native features

    g_i=(1+tau rho_M(H_i))^(-p),
    rho_M(h)=Mh/(M+h),       M>=C/alpha,
    eta_i=g_i mu_t,          0<p<=1.

FFD's original-law total-variation comparison is

    sum_i ||eta_i-nu_i||_TV
                     <=C_T[p+alpha^p+alpha]+o_j(1). (QFF6)

A common observation contracts total variation. By QFF3,

    M_(h_m)(eta_0,eta_1)
       <=C_T[m^(-1)+p+alpha^p+alpha]
                            +C exp(-c_B m)+o_j(1). (QFF7)

In particular neither a square root nor a colour-floor loss is introduced at this physical fine face. The p in this formula is the native HEIGHT-power parameter. It is not the small binary-risk degree appearing in older stable-tail estimates.

## 4. A larger permitted age weight, with the same limit order

Set

    L=log(1/alpha),       m=log L,
    p=c_p log L/L,        M=alpha^(-K), K>1,
    e_fine=L^(-B),       delta=c_w log m/m,
    w(h)=(H/h)^delta,

where c_p>0, H is fixed and 0<c_w B<1. Then

    w(e_fine)=m^(c_w B+o(1)),

so every term on the right side of QFF7 tends to zero after multiplication by w(e_fine). In particular

    w(e_fine)int_0^T psi(t) M_(e_fine)(eta_0,eta_1)dt ->0 (QFF8)

for a fixed bounded nonnegative physical-time weight psi, with the original j limit taken first at every fixed finite parameter tuple. The passive version follows directly from QFF5. The compatible age window is wider than FFD's sufficient Hellinger choice c_w B<1/4; no claim is made that the other parts of the old Hellinger ledger automatically transfer to this different entropy.

## 5. Coarse positivity and the remaining equation

For clarity, quadratic overlap also detects common coarse observation. If each physical cohort has mass at least m0>0 in one fixed compact phase set, and a fixed common observer has a strictly positive continuous density, then integrating on any fixed output ball gives a strictly positive lower bound for M. The constant depends on that observer, compact set and m0. This elementary observation must be matched to the actual native live-mass/exit bounds before being used in a target argument.

QFF supplies the true fine face for the SAME quadratic entropy as DPW. One must still derive its complete physical source and tail ledger, retain every temporal/coarse/initial/terminal face and exit, and justify any transfer of signed operational currents. Bounded first variations alone do not identify two different physical laws or make the large residual tail small.

