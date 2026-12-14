# The universal potential amplitude has all exponential moments

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **EAM37**.
Status: proved quantitative moment upgrade and normalized-kernel
regularity consequences; independent audit requested. No sign for the
complete normalized covariance-copy/current is inferred.

## 1. Exact inputs and quantitative claim

Use the explicit universal potential and its uniform-source majorant
from USP37, `potential_universal_score_superpotential_and_copy_defect.md`,
frozen blob `066544f4eded3babe505acc900ebde741d4d5edb`, with audit
`b8c49ba7be0d5e64522b74b7d201182e1478298c`. Read also the complete
PMI37 source `repair_student_potential_mark_increment_bounds.md`,
`68cb258ad218967e85a6f72472db5ad08a960540`, and its independent audit
`dbe6c16d725d1c3c6a7b37db41d2f99b84b513b4`.

The full CFC35/RTO35 sources underlying those statements were read:
`9b4d41fb047eb8281481c3d0de39505b6f4ad87a` and
`b892602da21bb595d11a16dc13a3cc885e57455c`. All observer parameters,
including its positive intensity and own-time cap, are fixed structural
parameters. No intensity is sent to zero in the estimates below.

Write `beta_s=sigma/2 in (0,1)`. The majorant B_N(t) of USP37 satisfies
the stronger quantitative bound

    sup_(t<T) ||B_N(t)||_(L^p(N))<=C p^(1-beta_s), p>=1.    (E1)

Consequently, uniformly in t and the declared potential age cutoff,

    P(B_N(t)>x)<=C exp(-c x^(1/(1-beta_s)))                 (E2)

after adjusting constants for small x, and

    E_N exp(lambda B_N(t))
         <=C exp(C lambda^(1/beta_s)), lambda>=1.           (E3)

Every fixed positive exponential moment is therefore finite. USP37
only asserted finite power moments; E1--E3 supply the missing stronger
estimate instead of assuming that those power moments implied it.
The claim remains a supremum of expectations at deterministic times,
not an estimate of the random supremum over all times.

## 2. Quantitative inverse-clock moments from the actual truncated sums

CFC's two separated subintervals give positive truncated-stable masses
S_1,S_2 and the exact directional comparison

    g^(beta_s)<=C min(S_1,S_2)^(-beta_s),                   (E4)

for the normalized inverse velocity block g of GSC/USP. The subinterval
lengths and their positive truncation levels are fixed. Each retained
mass S has Laplace transform

    E exp(-lambda S)
       =exp{-c_* int_0^(A_*) (1-exp(-lambda a))
                                             a^(-1-beta_s)da}
       <=C_0 exp(-c_0 lambda^beta_s), lambda>=0.            (E5)

The inequality follows by subtracting the finite tail above A_* from
the full stable Laplace exponent. Its loss is a fixed additive constant
in that exponent. The values c_*,A_* are positive structural constants;
no small-mark or receiving tail is deleted from the physical process.
These are retained pieces of the independent observer covariance.

For p>=1, the positive Laplace formula for negative moments and E5 give

    E S^(-beta_s p)
      <= C_0/[Gamma(beta_s p)]
               int_0^infinity lambda^(beta_s p-1)
                                      exp(-c_0 lambda^beta_s)d lambda
      = C_0 c_0^(-p) Gamma(p)/[beta_s Gamma(beta_s p)].       (E6)

The ratio of gamma functions, or Stirling's formula with bounded
small-p adjustment, yields

    ||S^(-beta_s)||_p<=C p^(1-beta_s).                      (E7)

Apply this to both retained masses and use E4 to obtain

    ||g^beta_s||_p<=C p^(1-beta_s).                        (E8)

Only the direction needed by the score clock is used. A generic
inverse matrix entry to an arbitrary growing power is not assigned
the same exponent without the displayed comparison.

## 3. Quantitative near/late integration for the potential amplitude

Let b_0 be USP's fixed positive soft-ball exponent and
`delta_0=b_0/sigma`. Its majorant is

    B_N(t)=C int_t^T h_u^(-1) g_u^beta_s
          min(1,[h_u/(u-t)]^delta_0 g_u^(-b_0/2))du,
    h_u=T-u.                                             (E9)

Put h=T-t and split at u=t+h/2. On the early half, h_u>=h/2;
discarding the minimum and applying E8 gives an Lp bound at most
`C p^(1-beta_s)` after integration over an interval of length h/2.

On the late half, use the second branch of the minimum. Its Lp
integrand is bounded by

    C h^(-delta_0) h_u^(-1+delta_0)
                         ||g_u^(beta_s-b_0/2)||_p.         (E10)

Here `0<b_0<sigma`, so the power of g is positive and smaller than
beta_s. E8 and monotonicity of Lp norms give

    ||g^(beta_s-b_0/2)||_p
       <=C p^((1-beta_s)(1-b_0/sigma))
       <=C p^(1-beta_s),                                  (E11)

with a harmless bounded adjustment when the intermediate norm index
is below one. The deterministic kernel in E10 is integrable with
a structural integral independent of h. Minkowski proves E1.
Temporal independence of the covariances is not used.

Markov's inequality with an integer p comparable to
`x^(1/(1-beta_s))` proves E2. It follows that a sufficiently small
fixed multiple of `B_N^(1/(1-beta_s))` has a finite exponential
moment. Young's inequality, with conjugate exponent 1/beta_s, then
proves E3. Alternatively the series for `E exp(lambda B_N)` converges
directly because the nth root of `lambda^n E B_N^n/n!` is
`O(lambda n^(-beta_s))`. This also checks all fixed lambda without
appealing to an unproved exponential-moment implication.

## 4. Legitimate normalization of the exponential convolution kernel

For the finite-cutoff universal potential, put

    w_N(e)=exp(-gamma P_N^epsilon(t,e)),
    k_N(e)=K_(Gamma_t(N))(e)w_N(e),
    m_N=int k_N(e)de,
    Kcal_N(e)=k_N(e)/m_N,                                 (E12)

where gamma>=0 is fixed. USP proves `0<=P_N<=B_N(t)` at EVERY
displacement. Therefore

    m_N^(-p)<=exp(p gamma B_N(t)),
    sup_(t,epsilon) E_N m_N^(-p)<infinity                  (E13)

for every fixed finite p. Kcal_N is a positive convolution kernel
of mass one for each realization, and its bounded feature ratio is
unchanged. There is still no deterministic lower bound for m_N itself.

The same inverse-mass bound holds after EVERY current boundary
variance addition: USP's boundary invariance leaves P_N and B_N
unchanged, so the new mass

    m_(N,b)^+=int (K_Gamma*G_b)(e) w_N(e)de

is also at least `exp(-gamma B_N(t))`. This statement is uniform in
the current variance mark b and keeps that mark's actual Gaussian law.

## 5. The physical affine-contrast error survives normalization

PMI gives the literal mark estimate

    |Delta P_N|<=L_N(t)min(kappa_t|w|,1)

with all finite moments of L_N and
`E[(1+L_N)^p g_t^q]<infinity` for each fixed p,q in the needed
ranges. For the normalized multiplier `Q_N=w_N/m_N`, the mass is
source-independent, so

    ||Q_N||_infinity<=m_N^(-1),
    |Delta Q_N|<=gamma m_N^(-1)L_N min(kappa_t|w|,1).        (E14)

Holder, E3 and PMI's finite joint moments imply

    E_N[m_N^(-2)(1+gamma L_N)^2 kappa_t^sigma]
                                            <=C_gamma/(T-t). (E15)

Correlation of the current covariance, mass and potential is retained.
This is not a factorization into independent expectations.

Apply the already proved ACP/PMI physical product inequality with
the actual affine cap field `xi=(H+f_1-f_0)/(2H)` and the multiplier
Q_N. For any uniformly bounded output multiplier psi, all physical
receiving marks give

    |E int_0^(T-epsilon) int dy psi_t(y)
                       Gamma_q(xi,K_(Gamma_t) Q_(N,y))dt|
        <= C_gamma ||psi||_infinity
                            sqrt((M/H)log(T/epsilon)).     (E16)

The actual source term is O(M/H), since the normalized kernel has
mass one. This is a genuine uniform estimate for the same original
row, priors and height ledgers. It does not by itself identify the
whole weighted entropy defect with a term containing xi.

## 6. Exact normalized current-variance defect

Normalization does not make the true copy a common convolution.
At a current variance mark b, use USP's exact unnormalized defect

    D_b=w_N(K_Gamma*G_b)-(w_N K_Gamma)*G_b,
    Delta m_b=m_(N,b)^+-m_N=int D_b.

The normalized actual receiving kernel differs from the convolution
of the normalized old kernel by

    Kcal_(N,b)^actual-Kcal_N*G_b
       =[D_b-(Delta m_b/m_N)(k_N*G_b)]/m_(N,b)^+.           (E17)

This identity is exact, and its right side has total mass zero.
It retains both the receiving potential increment inside D_b and
the mass correction. A complete entropy calculation still has to
evaluate it at the appropriate actual or interpolated Euler decision.
E13--E15 make its fixed normalization factors integrable; they do not
give it a favorable sign or convert it into an actual physical action.

## 7. Scope of the improvement

EAM removes a specific obstruction left open in USP: exponential
weights and inverse kernel masses are now quantitatively integrable
at every fixed structural gamma. It also preserves the rigorously
small physical xi product error after normalization. The constants
can depend on gamma and the fixed observer/ellipticity parameters,
but not on H,R, the age cutoff or the native classical stage.

The complete corrected functional still contains the nonlocal
kernel/potential cross term and E17's true covariance defect. Neither
is automatically a xi product. No closing current inequality or
unrestricted Holder result is claimed by this moment upgrade.
