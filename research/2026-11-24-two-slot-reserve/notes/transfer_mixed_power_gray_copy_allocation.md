# The gray coordinate can pay its own copy at its natural power

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **MGC38**.
Status: proved mixed-power objective, source/endpoints interface and
gray-copy allocation, conditional only on the inherited actual-law
construction inputs specified below. The remaining mixed full current
is UNPROVED; the target remains open.

## 1. Why the gray exponent must be distinguished

GEL38,
transfer_gray_slot_entropy_energy_and_partition_law.md,
blob 65997730d16853fb949f4a887fbfaeafab1b2467, constructs an exact
three-feature square partition and pays its native action/energy.
Equal small powers in all three coordinates can nevertheless create
a large artificial Fisher in a tiny gray coordinate; the new
near-parallel diagnostics show why square partition alone is not
a full-current theorem.

Here the two ORIGINAL native colors retain the small exponent p.
The GRAY coordinate uses r_g=p k, its natural observer-scale power.
This is a new objective and requires its own actual optimizer.
It is not the equal-power GEL law under another name.

The mass-sensitive reserve is MSB38,
transfer_mass_sensitive_reverse_holder_reserve.md,
blob 774d5341a6747356b1fb72a362e40ad206cc705b. Its Gaussian moment
mechanism was already in FOA37; MSB gives the exact BRH corollary
needed for the small gray power mass.

## 2. Mixed-power definition and the unchanged native constraints

Retain the original v_0,v_1, their source inequalities, true exits,
full receiving tails and the notation G0,D,g of GEL38. For
0<epsilon<=1 define the same normalized features

    b_0=v_0/sqrt(1+epsilon), b_1=v_1/sqrt(1+epsilon),
    b_g=sqrt(g+epsilon)/sqrt(1+epsilon), sum_j b_j^2=1.

Fix k>=1 and p>0 with eta=p k<=1/4. Set

    r_0=r_1=p, r_g=eta, m_j=2/r_j, c=(k+1)/k.

For one ORIGINAL prior mu and one common Gaussian K_Gamma put

    P=K_Gamma mu,
    N_j(s_j)=int P^(1-r_j)[K_Gamma(s_j^(m_j)mu)]^(r_j),
    Qmix=c sum_j inf_(s_j>=0){
                         N_j(s_j)+k int(b_j-s_j)^2dmu},
    Zmix=Qmix-M.                                      (C1)

Every source decision is a function of the original physical source,
independent of the hidden Gaussian output and receiving mark. Define

    R_j=K(s_j^(m_j)mu)/P,
    B_j=K(R_j^(r_j-1)), J_j=K(R_j^(r_j)),
    C_j=s_j^(m_j)B_j.

Because r_j m_j=2 in EVERY slot, the canonical stationarity and
material prices remain

    s_j+(B_j/k)s_j^(m_j-1)=b_j,
    pi_j=2c k(b_j-s_j), 0<=pi_j<=2(k+1)b_j.            (C2)

The source minimizers and raw test have the same finite-sum
bounded/continuous structure as QSL and GEL:

    Psi_mix=c sum_j[(1-r_j)J_j+r_j C_j+k(b_j-s_j)^2],
    0<=Psi_mix<=c(3+k).                               (C3)

For fixed positive epsilon,p,eta and k, the existing QSL relaxed-graph
continuity, zero-slot continuation and bounded-test SLO/RFL construction
apply separately to the three powers. The raw objective is C3; the
constraints remain ONLY the TWO original native v_i inequalities.
The resulting law is a NEW common tag-blind actual law. Neither
a gray lower source inequality nor old-law optimality is assumed.

GEL's action and entropy estimates depended only on those original
constraints. They therefore hold on this new law, uniformly in
the three power exponents wherever their statements were uniform.

## 3. Endpoints and gray power mass

Let Q_p denote the original two-slot power-p Moreau functional and
let Q_eta be the one-slot power-eta version, both on the SAME current
prior. Two-homogeneity and the zero-source test give exactly

    Zmix=[Z2+Zg]/(1+epsilon),
    Z2=Q_p(v_0)+Q_p(v_1)-int(v_0^2+v_1^2)dmu,
    0<=Zg=Q_eta(sqrt(g+epsilon))-(G+epsilon M)
                                        <=k(G+epsilon M),        (C4)

where G=int g dmu. Thus the original coarse/fine value comparisons
survive with the same extra O(k(G+epsilon M)) error as GEL.
This is not a differentiation of a substitute functional.

At the actual gray optimum, testing s_g=0 in C1 proves the sharper
power-mass bound

    I_g:=N_g(s_g)
         <=k int b_g^2 dmu
         =k(G+epsilon M)/(1+epsilon).                (C5)

Also I_g<=M since s_g<=1. The mass-sensitive function

    Phi_M(x)=x log(eM/x), 0<x<=M, Phi_M(0)=0

is increasing. Hence any actual upper bound for the right side of
C5, truncated at M, bounds Phi_M(I_g) as well.

## 4. Exact physical decomposition and one literal covariance copy

For each slot use its own r_j,m_j and
e_j=r_j/(2-r_j). The true receiving completion is

    P_Q,j=c[S_j+E_rec,j+k|Delta(b_j-s_j)|^2],           (C6)

    S_j=(1-r_j)(J_j'-J_j)
             +(2-r_j)C_j[1-(B_j/B_j')^(e_j)],
    E_rec,j=r_j B_j' D_(m_j)(s_j',s_j(B_j/B_j')^(e_j))
                                                            >=0.

These are original source and receiver values. The deterministic
Gaussian covariance is common to all slots; its exact derivative
contributes the sum of their Fishers ONCE.

Choose beta=sigma/2, tau=T-t, and the same kinetic covariance form

    Gamma(t)=eta A_scale int_t^T (T-r)^(2/sigma-1)L_r L_r^T dr,
    kappa^2=K_sigma/[eta A_scale tau^(2/sigma)],
    K_sigma=2+4/sigma.                                 (C7)

Writing

    V_j=r_j(1-r_j)int P R_j^(r_j)|L_t^T grad log R_j|^2,

the literal gray copy is

    Copy_g=-(c eta A_scale/2)tau^(2/sigma-1)V_g.        (C8)

The coefficient eta here comes from Gamma', not from substituting
the gray exponent into a different observer. It equals r_g by
the declared choice; the two original colors keep r_i=p.

## 5. A declared gray floor pays its own copy

Let the original actual row obey q>=a>0. Fix once a positive
constant floor fraction a_g in (0,a], for example a_g=a/2.
Allocate ONLY the term c a_g S_g in C6 to the gray copy.
For the same prior, constant-row reassignment is exactly

    int S_g(z,Lw)mu(dz)=Bcal_eta(Lw).

MSB therefore gives

    c a_g int S_g dmu dnu_sigma
      >=c a_g c_* eta^beta kappa^(sigma-2)V_g
          -C eta^(1+beta)kappa^sigma Phi_M(I_g).       (C9)

The constants are structural, with c in [1,2], and independent of
p,k,epsilon,H and the native classical stage. No rough-row
covariance remainder has been assigned a sign.

By C7, the first coefficient on the right of C9 equals

    c a_g c_* K_sigma^(beta-1)
          eta A_scale^(1-beta)tau^(2/sigma-1).

Choose the fixed structural A_scale sufficiently small that this
is at least the magnitude of C8. It is enough to require

    A_scale^beta<=2a_g c_* K_sigma^(beta-1).

Consequently the allocated relaxed gray floor plus its ENTIRE
literal copy obeys

    c a_g int S_g dmu dnu_sigma+Copy_g
                          >=-(C eta/tau)Phi_M(I_g).   (C10)

The constant includes the now fixed A_scale. The stable lower bound
retains the full mark measure, not a discarded Gaussian core only.

This allocation leaves ALL of the following untouched:

    c int(q-a_g)S_g dmu dnu_sigma;
    c int q E_rec,g dmu dnu_sigma;
    c k int q|Delta(b_g-s_g)|^2dmu dnu_sigma;
    both original-color complete physical currents and their copies;
    the exact complete material current of all three native features.

In particular the genuine gray quadratic receiving credit is not
spent merely to pay the gray copy. The first displayed remaining
term is signed and includes the actual rough-row covariance;
it is not declared nonnegative. Keep combined currents on common
annuli until the inherited full-current passage justifies separation.

## 6. The actual gray-copy error is vanishing on the native window

Suppose the genuine entrance and original scalar-source ledger give

    G(t)<=C M/H

uniformly on the declared band, and take epsilon<=1/H.
Then C5 and monotonicity of Phi_M imply, for H/k sufficiently large,

    Phi_M(I_g)<=C (kM/H)log(eH/k).                    (C11)

Assume the original native fine/coarse age comparison retains

    log(tau_coarse/tau_fine)
                  <=C H log(CH)+C log k.             (C12)

Integrating C10 on this SAME actual history yields the explicit
gray-copy debit

    <=C M p k^2 log(eH/k)log(eH).                     (C13)

Indeed eta=p k, the factor H in C12 cancels the 1/H in C11,
and all remaining fixed constants are structural. This is not the
previous uncontrolled integral of G/tau: the new small factor
eta k=p k^2 is part of the established mass-sensitive reserve.

Choose

    k=p^(-a), H=p^(-b),
    0<a<1/2,  a<b<1-beta+a beta,
    epsilon=p^c_e with c_e>=b.                        (C14)

Then C13 is O(M p^(1-2a)log(e/p)^2), which tends to zero.
GEL's total native-material and declared energy costs are
O(M p^(b-a)log(e/p)); its additional fine value error is
O(M p^(b-a)). Both also vanish.

The restriction a<1/2 is indispensable in THIS displayed payment.
The interval for b is nonempty for every beta in (0,1), since
1-beta+a beta-a=(1-beta)(1-a)>0. For example a=1/4 and
b=(5-3beta)/8 are admissible for every stable order sigma<2.

The original-color adverse Cp clock, if established by a separate
enhanced current comparison, would retain the exponent
1-beta+a beta-b>0 from QPW. This note does not assume that missing
comparison has been proved.

## 7. Exact remaining obligation

The gray coordinate no longer requires an enhanced pk reserve:
its natural power eta=pk pays its own copy by C10, with the actual
small-mass error C13. The true gray receiving remainder and
quadratic square remain available for a further declared allocation.

What is still required is a full estimate for the REMAINING mixed
physical current, including c(q-a_g)S_g, both original-color rough
currents, their two copies, and the preserved complementary
receiving terms. This must be proved on the new actual law with
the original source constraints, or in a stronger valid static
class. A generic square-partition assertion already challenged by
near-parallel examples is not substituted here.

The exact native ledgers, bounded original-phase raw selector,
all physical tails, source/receiver distinctions and fixed parameter
order remain in force. No regularity parameter sector or complete
contradiction is claimed.

