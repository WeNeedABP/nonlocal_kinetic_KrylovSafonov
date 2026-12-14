# A full enhanced stable reserve for the complete binary two-atom prior

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **TAR38**.
Status: written proof, pending independent audit. This is a static proper-class
theorem for the constant physical row. It is not the full native-law estimate.

## 1. Statement and exact scope

Use QSE37 `ffc8eb9089f566b50757e9585d72eb0c371b3139`, corrected
QRR37 `e978ef57c3ccae83717a14998134b4a37c7ddf36`, and FSR38
`a1448e6a526cc5ac742a0b7d36022bf93183548a`.

Let mu=w_0 delta_{z_0}+w_1 delta_{z_1}, where w_i>0 and w_0+w_1=1.
At z_i the native binary feature v_i equals one and the other feature
equals zero. The prior is complete: there is no gray base atom.
Let Gamma be any positive covariance in phase dimension n, and L any
n-by-d physical map satisfying L^T Gamma^(-1)L=kappa^2 I_d.
Fix 0<sigma<2, 0<p<=1/4 and 1<=k<=c0/p, with c0 fixed.
Write c=(k+1)/k and beta=sigma/2.

For the same-prior QSE optimizer s_i, let R_i=A_i/P, B_i=K(R_i^(p-1)),
and let V_i be its literal physical Fisher

    V_i=p(1-p) int P R_i^p |L^T grad log R_i|^2.

At every true receiving phase keep the original native fields and the
canonical QSE sources. Put E_native=sum_i int mu(dz)int
|v_i(z+Lw)-v_i(z)|^2 nu_sigma(dw), where nu_sigma(dw) is any fixed
positive normalization of |w|^(-d-sigma)dw. P_Q denotes the complete
two-slot QSE physical current integrated against the CONSTANT row one.

There is a positive a_(d,sigma,c0), independent of p,k, weights,
separation, covariance and native receiving extension, such that

    P_Q+(k+1)E_native
       >= a_(d,sigma,c0) (p k)^beta kappa^(sigma-2)
                                                    * c(V_0+V_1). (T1)

The receiving extension only needs to make the matched current and
energy meaningful; finite symmetric annuli may be used first. More
precisely, the integrated regularized relaxation satisfies the claimed
lower bound as an extended integral of nonnegative completed terms.
If the actual current and energy are finite, T1 is an ordinary finite
inequality. No negative infinite part is subtracted from a positive
infinite part.

There is no Cp defect in T1. The theorem does NOT cover general priors,
fractional native amplitudes, an arbitrary source-dependent physical
row, its source-feasible optimizer, or a native evolving history.

## 2. Exact two-atom source algebra

Let a=z_1-z_0, r^2=a^T Gamma^(-1)a, q=1-p,

    K_i(y)=K_Gamma(y-z_i),  P=w_0 K_0+w_1 K_1,
    Acal_i=int P^(1-p)(w_i K_i)^p,
    chi_i=Acal_i/w_i,
    M_i=(w_j/w_i)^q exp(-p q r^2/2),  j=1-i.          (T2)

Here K_i denotes a translated Gaussian only in this section; the
allocated receiving penalty below is always written Krec.
The exact source optimization is scalar on each colored atom:

    s_i=k/(k+chi_i).                                 (T3)

Since 0<q<1 and max(1,x^q)<=(1+x)^q<=1+x^q,
Gaussian integration gives

    max(1,M_i)<=chi_i<=1+M_i.                        (T4)

For an arbitrary phase shift h, the same calculation gives

    B_i(z_i+h)/s_i^(2-m)
       >= M_i exp(q (z_j-z_i)^T Gamma^(-1)h),         (T5)

where m=2/p. Indeed R_i=s_i^m w_iK_i/P, and hence
R_i^(p-1)=s_i^(2-m)[1+(w_j/w_i)K_j/K_i]^q.
Retain its second term x^q and integrate against K(y-z_i-h).
The exact Gaussian exponential moment produces T5 and the factor
exp(-p q r^2/2), with no approximation in p or the weights.

## 3. A full stable lower bound from the common color

Use FSR38 with Krec=k/2, corresponding to eta0=1/2 in QRR. Since
chi_i>=1 and p k<=c0,

    (m-1)chi_i/((m-1)chi_i+Krec)>=c_(c0)>0.          (T6)

Therefore FSR's positive receiving credit for color i is at least
a fixed positive multiple of

    k w_i s_i^2 [1-(B_i(z_i)/B_i(z_i+Lw))^epsilon]_+^2,
    epsilon=p/(2-p).                                (T7)

Set b=L^T Gamma^(-1)a. If b=0, both Fishers vanish and T1 follows
from FSR/BRH's nonnegative global relaxed current. Assume b!=0.
Let j be the common color, so w_j>=1/2; the other index is i.
Define

    ell_j=log(1+1/M_j).

Equations T4-T5, in the sign of w directed toward the other source,
imply

    [1-(B_j(z_j)/B_j(z_j+Lw))^epsilon]_+^2
       >= [1-exp(-epsilon(q |b| u-ell_j))]_+^2,      (T8)

where u is the signed component of w in that direction. Orthogonal
integration of the isotropic stable measure is exactly a fixed
positive multiple of |u|^(-1-sigma)du. Thus the stable integral of
the right side in T8 equals a fixed constant times

    (epsilon q |b|)^sigma
       int_{epsilon ell_j}^infinity
          [1-exp(-(v-epsilon ell_j))]^2 v^(-1-sigma)dv.

On v>=epsilon ell_j+1 the bracket is at least (1-e^(-1))^2.
The last integral is consequently at least
c_sigma (1+epsilon ell_j)^(-sigma). Both the singular small marks
and the full infinite tail are kept in the nonnegative integral;
no negative remainder is discarded.

Since the common color has

    M_j<=1, chi_j<=2, s_j>=1/3, w_j>=1/2,

and epsilon q is bounded above and below by fixed positive multiples
of p, its single positive receiving credit obeys

    S_total >= c_(d,sigma,c0)
          k (p |b|)^sigma/[1+p ell_j]^sigma.         (T9)

Here S_total includes all colors; using the common color alone only
lowers the nonnegative sum.

## 4. Exact Fisher bound, including arbitrarily rare sources

At output y, put theta_j=w_j K_j/P. The exact score is

    L^T grad log R_i=+/- theta_j b.

Because theta_j^2<=theta_j^(1-p),

    V_i <= p q |b|^2 s_i^2
                int (w_iK_i)^p(w_jK_j)^q
         = p q |b|^2 w_i s_i^2 M_i.                 (T10)

Let

    T=sum_i w_i s_i^2 M_i,
    D=p r^2,
    W=p |b|^2/kappa^2 <= D.                         (T11)

The last inequality follows because Gamma^(-1/2)L/kappa has
orthonormal columns. T10 implies

    (p k)^beta kappa^(sigma-2)(V_0+V_1)
                   <= kappa^sigma p^beta k^beta W T. (T12)

## 5. Elementary rarity/separation bound

Let rho be the rare weight, 0<rho<=1/2, and
L0=log((1-rho)/rho)>=0. Then

    M_rare=exp(q(L0-D/2)),
    M_common=exp(-q(L0+D/2)),
    ell_common=log(1+exp(q(L0+D/2))).                 (T13)

From T3-T4,

    T_rare <= exp(-p L0-q D/2)
                  min{1,k^2 exp(-2q L0+q D)},
    T_common <= exp(-q(L0+D/2)).                    (T14)

We claim uniformly in all parameters of T1 that

    T [1+p ell_common]^sigma
                      <= C_(sigma,c0)(1+D)^sigma exp(-3D/8). (T15)

To check the rare term, split at L0=D+2 log(k)/q.
Below that threshold, T_rare<=exp(-qD/2), while
1+p ell_common<=C_(c0)(1+D). Here p log k is bounded uniformly
when k<=c0/p and p<=1/4. Above that threshold,
k^2 exp(-2qL0+qD)<=exp(-qL0), so T_rare<=exp(-L0-qD/2).
Multiplying by the polynomial [1+p ell_common]^sigma and taking
the supremum in L0 gives the same bound. For the common term,
the exponential exp(-qL0) in T14 absorbs its L0 polynomial directly.
Finally q>=3/4 gives exp(-qD/2)<=exp(-3D/8), proving T15.

This split is why exponentially rare weights cannot defeat T9:
their potentially distant receiving threshold is polynomial in L0,
while the optimized rare-source Fisher carries its source attenuation.

## 6. Comparison and completion

Equation T9, in the variables T11, is

    S_total >= c kappa^sigma k p^beta W^beta
                                      /[1+p ell_common]^sigma.

By T15 and W<=D,

    k^(beta-1) W^(1-beta) T[1+p ell_common]^sigma
       <=C D^(1-beta)(1+D)^sigma exp(-3D/8) <= C',

since k>=1 and beta<1. The final scalar function is bounded on
[0,infinity). Hence

    S_total >= c' (p k)^beta kappa^(sigma-2)(V_0+V_1). (T16)

FSR's global constant-row decomposition is the sum of its nonnegative
BRH current and S_total. QRR with eta0=1/2 gives

    P_Q+(k+1)E_native >= c int R_(k/2) dmu dnu.

Insert T16. This proves T1. No covariance-copy term was added or
reused; c(V_0+V_1) is only the Fisher appearing in that literal copy.

## 7. Consequence and exact remaining extension

The rare/common calibration from the preceding window is not merely
positive on one chosen annulus. In the entire complete two-atom
binary class, one common complementary source supplies the full
enhanced stable reserve, uniformly through arbitrary rarity and
Gaussian separation. This sharply distinguishes that class from
the one-slot/gray-base obstruction.

For a general complete prior there is no single common atom whose
negative-power Gaussian backprojection has T5 with one explicit
odds ratio. The next executable problem is to replace T5 and T15 by
a same-prior source/output/base-source disintegration, allocating
cross-color triples to their actual complementary receivers. BHC38
supplies one exact allocation but its O(log k/k) discarded pair-noise
price is not an acceptable Cp error. Retain that term or pay it by
a further nonnegative resource. The rough selected row and source
constraint remain unproved even after the static comparison is
extended.

