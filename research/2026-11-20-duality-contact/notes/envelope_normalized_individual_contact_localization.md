# NIC35 — Normalized convexity localizes every late contact

20 November 2026. Author: `/root/envelope`. **Written auxiliary theorem;
independent review requested.** The unrestricted target remains open.

Input: RCH35, `root_reference_density_contact_receiver_height.md`, exact
`95081ce2870df75dfa007ca4adc87be926b4dd1c`; ECR35 v2
`932eab201fe6a245074b3dbfcb6f5496917ce173` and
DCP35 v2 `271ca78869e7893ef6941388e94f48e041c06dee`. RCH supplies the explicitly
scoped uniform pointwise bound below. This note proves a geometric consequence
and does not transfer resources between different laws.

## 1. Normalization and supplied pointwise control

Retain RCH's notation

    f_alpha=exp(−alpha F_alpha/2),       F_alpha≥0,
    Q_alpha(t)=alpha c Qbar(t),       c>0 fixed,
    Gamma_alpha=conv(q_alpha−fhat_alpha),
    U_alpha=q_alpha−Gamma_alpha,       H_alpha=1−U_alpha.

The majorant fhat_alpha≥f_alpha agrees with the original field at every
legal active contact. The original receiving gap remains U_alpha−f_alpha.
The entire initial contact domain of radius O((alpha c)^(-1/2)) is made legal
BEFORE applying RCH; this note does not retroactively remove that premise.

On a fixed positive reference-age band and fixed compact sender neighborhood
K_plus, RCH gives

    0≤H_alpha(t,z)≤alpha C_H.                                (N1)

Here C_H retains the original entrance allowance, the full normalized original
source A0, the reference density constant, c, and the fixed geometry. In the
native application the normalized original source generally has a structural
nonzero limit. It must NOT be silently deleted when c decreases.

Define

    phi_alpha=(Gamma_alpha+1)/alpha
             =c qbar+H_alpha/alpha.                        (N2)

This function is convex in the whole phase variable. Globally

    phi_alpha≥c qbar,                                      (N3)

because Gamma_alpha≥q_alpha−1. On K_plus it satisfies

    0≤phi_alpha≤C_phi:=c sup_(K_plus)qbar+C_H.               (N4)

Assume Qbar is uniformly positive on the time band, Qbar≥q_* I, and uniformly
bounded there. These are already RCH's fixed transported-quadratic hypotheses.

## 2. Every individual contact is structural

Let K be a compact subset of K_plus with a fixed Euclidean phase margin
delta>0: B_delta(z)⊂K_plus for z∈K. Write R_K=sup_K|z|. Any supporting slope
p of phi_alpha at z∈K obeys, by testing z±delta e for every unit vector e,

    |p|≤P:=C_phi/delta.                                    (N5)

Its affine support ell(z')=a+p dot z' has

    |a|≤A:=C_phi+P R_K.                                    (N6)

Every genuine active contact z_i obeys

    ell(z_i)=c qbar(t,z_i)+(1−fhat_alpha(t,z_i))/alpha
                ≥c qbar(t,z_i)≥(c q_*/2)|z_i|².             (N7)

Let L=c q_*/2. Since ell(z_i)≤A+P|z_i|, N7 gives

    |z_i|≤R_c:=[P+sqrt(P²+4LA)]/(2L).                       (N8)

This holds for EVERY active contact, independently of its barycentric weight,
alpha, and the classical-stage index. No exceptional small-weight contact is
discarded. The constants may depend on c and the RCH data, exactly as displayed.

Thus the large initial contact domain needed to establish RCH collapses, on
the later fixed sender/age compact, to a structural contact compact. This is
a consequence of the PDE-produced normalized envelope bound N1, not of
global boundedness of f alone. JPE's earlier O(alpha^(-1/2)) radius remains the
appropriate preliminary bound before N1 is available.

## 3. Pointwise original contact height and gradients

At each active legal contact fhat_alpha=f_alpha. Put

    J_alpha(F)=(1−exp(−alpha F/2))/alpha.

Then N7 and N8 give

    0≤J_alpha(F_alpha(z_i))
       =ell(z_i)−c qbar(z_i)≤C_J:=A+P R_c.                  (N9)

If alpha C_J≤1/2, invert the exponential exactly:

    F_alpha(z_i)=−(2/alpha)log[1−alpha J_alpha(F_alpha(z_i))]
                 ≤4 C_J.                                  (N10)

This is a POINTWISE bound at every active contact, not merely an averaged
source-to-contact bound. It does not require a separately assumed exponential
floor at those contacts: the floor f_alpha(z_i)≥1−alpha C_J≥1/2 follows from
N9 itself. A floor on arbitrary full velocity RECEIVERS remains a separate
premise when converting their exponential losses to original heights.

At a smooth original contact, the common supporting gradient identity is

    p=c Qbar z_i+(1/2)f_alpha(z_i) grad_z F_alpha(z_i).

Consequently

    |grad_(x,v) F_alpha(z_i)|
      ≤4[P+c||Qbar|| R_c].                                 (N11)

The full original phase gradient is structural at every such contact. This
does not bound original gradients away from the contact set.

## 4. Consequence for the RCH receiver carrier

For senders in K throughout the declared age band, ALL selected contacts lie
in the fixed ball B_(R_c). RCH's restricted contact compact Kc can therefore
be chosen once to contain that ball. Its receiver-height estimate R10 then
has no discarded contact mass for these sender-restricted occupations. The
bound still belongs to the SAME reference-to-contact coupling and its same
calendar-time, Lebesgue-velocity receivers. No density or kinetic continuity
equation for the contact-position marginal has been obtained.

The source and entrance constants must stay in C_H. If they were zero in a
separately declared source-free model, N1 might scale linearly in c, and N5–N10
could improve accordingly. The native normalized source is not source-free;
there is no such promotion here. In particular c→0 need not leave R_c or C_J
bounded under the actual RCH hypotheses.

## 5. Next precise interface

The normalized convex potential has bounded slopes and genuine compact
contact normals. Its Legendre dual therefore has structural maximizers on
normal compacts. At almost every normal the maximizer is a SINGLE genuine
original contact, which provides a canonical alternative to arbitrary active
barycentric selection. The next note derives that exact dual kinetic identity
and prices its original full receivers. Smoothness of the dual gradient is
not assumed, and remains a possible hypoelliptic regularization obligation.
