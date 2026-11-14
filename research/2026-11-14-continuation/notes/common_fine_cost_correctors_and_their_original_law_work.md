# Common fine-cost correctors and their original-law work

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **FCF**, version 1.
Status: positive common-field construction, exact generators, and
ordinary native work estimates. The signed receiver reaction remains
OPEN. Independent audit requested.

The complete fine costs produce one common bounded near-bit field.
Both a complementary-cost average and the literal ratio of the two
costs work. For the ratio, its extra ground/denominator commutator is
paid on the ORIGINAL natural law, rather than renamed a new native
law. The scale of the receiver separation and the remaining singular
trace are displayed at the end.

## 1. Two prefixes and natural rather than Feynman--Kac costs

Fix alpha and a LONG fine-cost prefix N<=c_*/alpha. Choose a SHORTER
observation prefix M<=N/2. Both positive floors exp(-N),exp(-M) are
fixed before the native classical/exit passage. Keep the same original
source-free continuation after t_0, immutable bit, and sharp decoder
as in MCF. No feedback population is used in this note.

Use MCF's complete bounded costs, now denoted

    b_i^T=m_tau B_i+ell_tau,
    B_i=1_{|theta_alpha(t,X)-i|>b alpha z},
    ell_tau(v)=int C_tau(y)1_{|tau(v+y)|>d_z}dy.        (FCF1)

Here 0<=ell_tau<=m_tau and the two good level sets are disjoint.
Consequently, with B=b_0+b_1,

    m_tau<=B<=4m_tau,
    0<=B-m_tau<=2b_i  for BOTH i.                     (FCF2)

Let Q be the SAME original natural Markov generator. Define

    k_i^T(t,z_phase)=E^Q_(t,z_phase)
           int_t^(T-tau_N) b_i^T(s,Z_s)ds/(T-s),
    D_N(z)=int_z^N m_(tau_* exp(-s))ds.               (FCF3)

These natural costs omit MCF's bounded Feynman--Kac multiplier.
They are pointwise comparable to MCF3 by structural constants,
because |L_qg/g|<=C_g on a fixed physical horizon. In particular
MCF's initial fine budget and PCL's actual pair-cost lower bound
transfer with structural factors. The extended identities are

    D_Q k_i^T=-b_i^T/tau,
    partial_t D_N=-m_tau/tau.                         (FCF4)

No sharp theta derivative is used. Let S=k_0+k_1. Positivity and
FCF2 give the important pointwise bounds

    D_N<=S<=4D_N,
    0<=S-D_N<=2k_i  for BOTH i.                      (FCF5)

The original physical g-weighted population mu_i=g M_i evolves
under Q plus the bounded potential c_g. This potential is retained
in every work estimate below; the population is not changed to a
Q^S law.

## 2. The actual horizon cost budget at every observation age

Let A_alpha(z) be the horizon-averaged original classifier cost
sum_i int b_i^T(T-tau,z_phase)dmu_i(T-tau), with the actual
time-domain indicators retained. The original LFB/MCF proof gives

    int_(z_min)^N A_alpha(z)dz<=C.                    (FCF6)

At a fixed current z, original semigroup propagation and the bounded
ground potential give, by positive horizon/time Fubini,

    int_J sum_i int k_i^T(T-tau,z_phase)dmu_i(T-tau)
                         <=C int_z^N A_alpha(s)ds.   (FCF7)

Only the common ORIGINAL population is used in this identity. For
example, propagate M_(T-tau) to M_(T-tau_s), compare its Q path
weight by the bounded ground factor, and then change T to the common
physical time. All enlargements are of nonnegative terms. Native
finite-j residuals in FCF6--7 are retained until the fixed alpha,N,M
passage.

Since D_N(z)>=c(N-z), all fields below have averaged own-bit error
at most C/(N-z), in particular C/N on z<=M<=N/2.

## 3. A complementary-cost common field with an exact generator

Define the deterministic three-valued spatial function

    phi_z(t,x)=0   on theta_alpha<=b alpha z,
               1 on theta_alpha>=1-b alpha z,
               1/2 elsewhere.                        (FCF8)

Its complementary costs satisfy m_tau|phi_z-i|<=b_i. Define

    U_N^T(t,z_phase)
       =D_N(z)^(-1) E^Q_(t,z_phase)
             int_t^(T-tau_N) m_(T-s)phi_(z_s)(s,X_s)
                                                 ds/(T-s). (FCF9)

Then 0<=U_N<=1 and

    |U_N-i|<=k_i/D_N,
    D_Q U_N=[m_tau/(tau D_N)](U_N-phi_z).             (FCF10)

The denominator is deterministic because Q preserves constants.
Thus there is no hidden extra Doob transform in FCF10. In particular
the combined full generator has the literal pointwise bound
|D_Q U_N|<=C/(tau N) on the shorter observation prefix.

Let O_M be the actual (T,t) observation domain after t_0 and before
z=M. The ordinary native work is

    int_(O_M) int |D_Q U_N|dmu dt dT<=C/N,
    int_(O_M) int Gamma_Q U_N dmu dt dT<=C/N.          (FCF11)

To check the first estimate, use
|U_N-phi_z|<=|U_N-I|+|phi_z-I|. After dt=tau dz,
its right side is bounded by

    C int_(z_min)^M [A_alpha(z)/D_N(z)
          +D_N(z)^(-2)int_z^N A_alpha(s)ds]dz<=C/N.   (FCF12)

For the second, use the exact original-law square identity for
(U_N-I)^2. Both endpoint errors are O(1/N) by FCF7, the full
generator term is paid by FCF11's first inequality, and the
bounded c_g term is at most the ordinary own-bit value integral.
All velocity marks occur in Gamma_Q.

## 4. The literal ratio corrector on the original law

Define

    F_N=k_0/S,          E_N=(S-D_N)/D_N.               (FCF13)

The notation E_N here denotes a scalar common cost field, not an
observation expectation. Then

    0<=F_N<=1,  0<=E_N<=3,
    |F_N-i|<=k_i/D_N,  E_N<=2k_i/D_N  for both bits.  (FCF14)

The exact common-cost equation is

    D_Q E_N=[m_tau E_N-(B-m_tau)]/(tau D_N).           (FCF15)

By the same calculation as FCF12 and FCF2,

    int_(O_M) int (|D_Q E_N|+Gamma_Q E_N)dmu dt dT
                                                   <=C/N. (FCF16)

For the Gamma estimate use E_N^2<=3E_N at the endpoints and the
bounded potential term. The field's nonnegativity and FCF14 keep
every value term within the original fine-cost budget.

The literal quotient identity is

    D_Q F_N=R_N-Gamma_Q(E_N,F_N)/(1+E_N),
    R_N=[F_N B-b_0]/(tau S).                          (FCF17)

Equivalently, the left side plus its displayed commutator is
D_(Q^S)F_N. The work estimate is nevertheless on the ORIGINAL Q.
For either current bit,

    |F_N B-b_0|<=B|F_N-I|+b_I.

Thus int_(O_M) int |R_N|dmu dt dT<=C/N. Applying the original-law
square identity to (F_N-I)^2 yields the mixed term

    2(F_N-I)Gamma_Q(E_N,F_N)/(1+E_N).

At each parent, Cauchy--Schwarz in the complete mark measure and
Young's inequality bound its absolute value by

    (1/2)Gamma_Q F_N+C Gamma_Q E_N.

Absorb the first term and use FCF16. This proves

    int_(O_M) int Gamma_Q F_N dmu dt dT<=C/N,
    int_(O_M) int |D_Q F_N|dmu dt dT<=C/N.             (FCF18)

The second follows from FCF17 and integral Cauchy--Schwarz using
FCF16 and the first estimate. Hence the denominator commutator is
actually paid in ordinary occupation. A mere bounded ratio S'/S
would not by itself have proved this fact.

These identities can first be read at finite classical stages with
bounded rewards and finite cutoffs. The bounded Markov potential
representation supplies the extended generator and martingale
square identities for the sharp rewards; lower semicontinuity
retains the complete nonnegative mark form. No pointwise velocity
derivative of q, theta, S, or either corrector is asserted.

## 5. Near-bit approximation and the two-prefix order

For either common field B_N=U_N or F_N, FCF7 gives

    int_J int |B_N^T(T-tau)-I|dmu<=C/N,  z<=M,
    int_(z_min)^M int_J int |B_N-I|dmu dT dz<=CM/N.    (FCF19)

The original observation-mass bounds transfer these value estimates
to IRA/RKR. Thus replacing the immutable bit by the field preserves
the bounded integrated fine risk when M/N is bounded, and has a
vanishing coarse value error if N tends to infinity.

A fixed-floor trace weight is legitimate only with its ACTUAL
short-prefix loss. If that weight is at most C_M, FCF11 or FCF18
gives C_M/N, not a uniform-in-M trace. One can choose a separate
long N and short M with C_M/N->0, provided N remains in the native
fine range and both are fixed before the native j passage. This
does not authorize dividing by a small receiver-separation factor
and continuing to call the resulting error C_M/N.

For example the RFS pointwise SAME-field square estimate still
holds for these T-dependent fields, but its fixed-H horizon
factorization must not be reused. If

    G_N(T,t)=int Gamma_Q B_N^T(t,z_phase)dmu(t,z_phase),

the known bound is the TRIANGULAR ordinary work

    int_(z_min)^M tau(z) int_J G_N(T,T-tau(z))dT dz<=C/N. (FCF20)

It is not a bound on the same integral with tau(z) removed.
RFS's absolute reaction replacement can still be bounded on the
short prefix by C sqrt(exp(M)/N), up to structural tau_* factors:
apply Cauchy--Schwarz with tau and tau^(-1) to the actual integral
of sqrt(G_N). Its value part is O(M/N). A sufficiently shorter
M therefore gives a paid replacement, but no receiver transport
or collision sign follows from it.

## 6. The receiver separation scales as z/N

For the literal ratio F_N, PCL and the comparison of natural and
Feynman--Kac costs imply that every opposite-bit receiver pair
with common raw focal f=X_i+tau W_i obeys, for z<=M<=N/2,

    F_N(t,X_0,W_0)+1-F_N(t,X_1,W_1)>=c z/N,            (FCF21)

after the structural initial z. Indeed each denominator S is at
most C N and PCL gives k_0(receiver0)+k_1(receiver1)>=c z.
The full displacement cost is retained through F_N's definition,
so no initial-velocity restriction is needed for FCF21.

Take the zero-extra-Gaussian IRA experiment, where the two receiver
states in the balanced posterior pair have the same raw focal F.
Let A_N(T,t)=int |F_N-I|dmu. RFS's square comparison and the exact
balanced pair marginals give the valid schematic bound

    (c z/N)R(T,z)
       <=C A_N(T,t)+C sqrt(R(T,z)G_N(T,t)/z).          (FCF22)

Constants include the original observation mass comparison.
Young's inequality therefore yields

    R(T,z)<=C (N/z)A_N(T,t)
                              +C (N^2/z^3)G_N(T,t).  (FCF23)

The first term only supplies the familiar order 1/z horizon
bound. The second requires a singular trace not furnished by
FCF20. Even the crude fixed-floor bound gives a loss of order
N exp(M), rather than a vanishing error, after using the ordinary
O(1/N) square work. Choosing N larger does not repair this
particular division/Young argument.

This calculation is not a proof that every signed coupled test
fails. It identifies the exact amplification that an improved
signed estimate must avoid. Normalizing the costs creates a
common near-bit field and pays its ordinary work, but it also
normalizes the geometric pair separation by the same long scale.

## 7. What remains in the original signed current

For a direct cost-weighted pair potential let q_i(F)=int K_i dN_i
and let u be the original unrestricted posterior. The functional
Q_pair=int[u q_0+(1-u)q_1] has the exact differential

    dQ_pair=int[u dq_0+(1-u)dq_1+(q_0-q_1)du].         (FCF24)

The literal D_Q K running cost occurs in dq_i, but the final
posterior-variation term does not vanish. A live-field Brier
potential cancels its OWN posterior derivative by centering;
it does not remove the terminal-ground reaction in RKR10.
Replacing the bit with FCF's field, even with the paid short-
prefix replacement above, still requires the genuine receiving
transport/collision identity and its parent/receiver commutator.
Neither full absolute receiving curvature nor that signed trace
is asserted in FCF.

Exact dependencies: MCF `6089f1d8d659daccad4dc4132495015b6910bfac`;
PCL `220cbeaefadbd7f3d512ba72298355b5877ae06d`;
RFS `1750efea8807ec9b854825811418703fdaf4d52e`;
RKR `bab46f6afa2c623590d1bcb012530cd2bbad71a4`;
and the original natural-law/cost identities cited in those files.

Provenance: /root proposed the literal normalized-cost field.
The complementary natural-Q average, the common-cost denominator
energy argument on the original law, and the precise two-prefix
and receiver-separation bookkeeping were derived here. The note
records positive work estimates and an OPEN signed-current gate,
not a resolution of the authoritative target.
