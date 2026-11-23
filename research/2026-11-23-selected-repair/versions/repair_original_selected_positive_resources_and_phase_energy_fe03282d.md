# Original selected current with explicit positive height resources

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **OPR37**.
Status: corrected refinement of OFR37's allocation; independent audit
requested. The native payment of the remaining signed gray clock is open.
The root's audit identified the inactive-height tangent omitted from
the first version's full-floor remainder. That exact version,
`677a6f604f7d53f80a58d84d2b5b402ce1f36d07`, is preserved under
`../versions/repair_original_selected_positive_resources_and_phase_energy_677a6f60.md`.
The correction below changes the full-floor allocation to S_exp;
the NCA controlled-down remainder remains S.

## 1. Same original objective and actual law

Use exactly OFR37
`a4af3c731401d64d26cc39e859b4c4bca3e0351b`, with its original
JCL/NCA/RTO raw optimizer, fixed Q>Q_0, strict reference slack,
observer intensity a/2, and complete shifted sources. OFR and OPI
were independently audited at
`851098529df6d7e8397186b6b6ad467fb25ca875`.
No new law, posterior, objective or source allowance is introduced.

Read the full NFR35 source
`458d6c63c06528355ea2416674d9b95c0b6781ea`, its matching audit
`dced7109b118cb35215c0cd1029a93376a3f517d7`, and the exact JCL/NCA
sources listed in OFR. All formulas below first apply on a finite
controlled annulus and a positive observation-age classical band.

Retain OFR notation: beta=B/H, ell=exp(-B), s=exp(-beta u),
g_i=exp(-beta f_i), tau=T-t, and

    F=F_0-R Ehat,
    Ehat=(1+ell)-s int(g_0+g_1)dmu.

At an active cap i, d=delta_w^2 f_i, the other cap is H, and

    delta_w^2(g_0+g_1)=-beta g_i d+S,       S>=0.      (P1)

The literal all-mark remainder S is OFR F2. Put dm=nu/2,
N_-=int_(E,d<0)|d|dm, s_0=eta+2kappa_h J_i. The strict reference
gives c>=-Q_0 N_-+s_0. The actual raw multiplier lambda_R and
the forced shift rho=lambda_R+R beta s g_i obey

    rho+p_0=lambda_R+p_R>=0.

The exact selected completed value is

    M_R=(rho+p_0)c
                +Q int_E[A_0+RsS-rho d]_+dm.         (P2)

## 2. Insert NCA before taking the negative part

On d<0 the covariance-averaged NCA inequality, with the original
same-prior backprojections, says

    A_0+RsS-rho d
      >=(rho+p_0)|d|+(R-1)sS/2+s Dbar_R,

    Dbar_R=sum_l g_l delta_w^2 phibar_l
             -(R-1)^(-1)sum_(l,sign)|Delta_sign phibar_l|^2.  (P3)

In P2 discard the nonnegative integral on d>=0, use x_+>=x on
d<0, and only then use the lower bound for c. Since rho+p_0 is
nonnegative, this proves

    M_R>=Ktilde_R+Q(R-1)s int_(E,d<0)S dm/2
                         -Q E_lead-Q E_sq/(R-1),     (P4)

    Ktilde_R=(p_R+lambda_R)[(Q-Q_0)N_-+s_0]>=0.      (P5)

Here E_lead and E_sq are precisely OFR F9. In particular the
complete source price p_0 has NOT been discarded or assigned an
adverse absolute value. No separate H^(-1) material/curvature
debit is needed in P4. This improves the allocation, not the
remaining positive-gap clock.

The difference from OFR's resource is explicit:

    Ktilde_R=K_R+Q p_0 N_-.

When p_0<0 this incorporates OFR's residual-gradient debit into
one nonnegative coefficient p_R+lambda_R; when p_0>=0 it retains
additional positive credit. These are alternative exact allocations,
not resources that can be added to one another.

At common H plateaus retain OFR's nonnegative current and assign
the additional resource in P4 to zero. This avoids any need to
designate a binding cap at a source where both constraints are
automatic. All non-plateau source identities remain literal.

## 3. Split the constant floor before applying NFR

For the complete dimensionless JCL loss L_R, including its
source-only gray constant, the following affine decomposition is exact:

    L_R=L_(R/2)+(R/2)(ghat_0+ghat_1-1-ell).

Its complete joint Bregman increment therefore equals

    D_joint,R=D_joint,R/2+(R/2)sum_i B_exp,i,         (P6)

where B_exp,i is the positive exponential height Bregman increment
from the same sender to the same receiver. NFR applied to the first
term keeps kappa_(R/2) of the frozen-height decision current. The
constant floor's linear decision term still cancels by the SAME old
Euler equation; the additional exponential term is decision-free.

Pairing the two physical mark signs in the second term of P6 gives
the sum of BOTH exponential Bregman remainders. Denote it by sS_exp.
At an active source its exact relation to the NCA remainder is

    S_exp=S+beta ell d_j=S-beta ell|d_j|>=0,

where d_j=delta_w^2 f_j<=0 at the inactive maximum. The inactive
height tangent has already been subtracted in the joint collision.
Thus S_exp, not S, is the remainder available without changing the
material source allocation. At a common H plateau define S_exp
directly as the sum of both paired exponential Bregman remainders.
Hence the full constant-a collision obeys

    C_a>=a kappa_(R/2) E_N P_N
                +(aR/2)s int mu(dz) int_all S_exp(z,w)dm.    (P7)

The definition of S_exp includes both active and inactive exponential
Bregman increments. Thus P7 is valid on all sources, including
common H plateaus, and for every receiving mark. It does not
discard the inactive receiving tail. This is a split of the
original R-loss, not the addition of a new regularizer.

The true RTO copy at intensity a/2 costs at most (a/2)E P_N.
For fixed structural R large enough that kappa_(R/2)>=3/4 and
C_B Q/(R-1)<=a/8, OFR's E_sq estimate pays the square term in
P4 and leaves at least (a/8)E P_N. No second copy adaptation
or decision reserve is added.

## 4. Complete improved current

The actual material source is unchanged from OFR:

    S_R=p_R(eta+delta J_i)
                  +p_R,j(C+2eta+aJ_j).

Use its nonnegative plateau version where appropriate. The leading
term still obeys the proved full Gaussian/Poisson estimate

    int E_lead dmu<=C F_0/tau.

Combining the exact source completion, P4 and P7 consequently gives

    F'>=(a/8)E P_N + int(S_R+Ktilde_R)dmu
          +(aR/2)s int int_all S_exp dm dmu
          +Q(R-1)s int int_(E,d<0)S dm dmu/2
          -(C Q/tau)F_0.                            (P8)

The controlled negative-curvature integral and Ktilde_R are
assigned zero on common H plateaus as in section 2. The full-floor
S_exp integral is not so restricted. P8 includes every physical tail,
the original material sources, the original covariance-averaged
raw optimization and the literal changed-decision copy.

All positive terms in P8 have nonnegative full-mark exhaustions.
The only negative majorant is the already established relative
F_0 clock. Thus the same finite-annular/current limiting clauses
as OFR apply; no new singular terminal limit is asserted.

## 5. Quantitative native content of the retained resources

The improved selected resource contains the actual multiplier:

    Ktilde_R>=(R-1) beta s ell
                   [(Q-Q_0)N_-+eta+2kappa_h J_i].   (P9)

Here the harmless lower bound p_R>=beta s ell(R-1) uses the
active-cap form p_R=beta s g_i(R+phibar_i-sqrt(ell/g_i)).
The larger weight lambda_R is retained in P5; P9 does not replace
it in any subsequent argument.

There is also a direct phase-energy interpretation. Define the
actual affine cap phase

    xi=(H+f_0-f_1)/(2H) in [0,1].

Since 0<=f_i<=H, the exponential Bregman formula gives, for every
receiver,

    exp(-beta f_i')-exp(-beta f_i)
                       +beta exp(-beta f_i)(f_i'-f_i)
                         >=(beta^2 ell/2)(f_i'-f_i)^2.

Using |Delta xi|^2<=(|Delta f_0|^2+|Delta f_1|^2)/(2H^2),
pairing and integrating yields

    int_all S_exp dm>=B^2 ell int nu(dw)|xi(z+L_t w)-xi(z)|^2. (P10)

Accordingly P8 retains at least (aR B^2 ell s/2) times the full
actual-row-independent stable energy of xi against the actual
prior. It also retains the stronger literal exponential remainder S_exp,
which should be used instead of P10 if its nonlinear receiving
information matters. These are two descriptions of ONE allocation.

## 6. The genuine future-buffer baseline and remaining gate

Disjoint cap activity gives D=f_0+f_1-H=min(f_0,f_1) and the exact
identity

    Ehat=(1+ell)(1-s)+s int[1-exp(-beta D)]dmu.       (P11)

Thus neither the future buffer nor gray height can be deleted when
P8 is written in terms of the signed gauge. Specifically,

    F_0=F+R Ehat.

The new positive resources are the actual dual-weighted height
action P5, the complete sources S_R, the all-mark receiving energy
P7, and the controlled negative-curvature receiving energy P4.
No proved estimate here bounds the required R Ehat/tau by those
resources, even after using the native own-zero entrance. In
particular an unweighted pooled J budget is not a D/tau estimate.

P8 removes a spurious remaining H^(-1) material debit from this
allocation and preserves the positive terms needed to test a
native observability argument. It does not establish a sublinear-R
error for GRC/SLC and does not prove the unrestricted target.
