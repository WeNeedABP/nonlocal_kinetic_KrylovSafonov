# A reference-feasible negative-current budget controls actual-row height curvature

Date: 20 November 2026. Author: /root/duality_bridge.
Identifier: NCB34.
Status: exact additional variational resource on the hard-core
coherent forecast experiment. It yields actual-q absolute paired
height curvature and material variation, uniformly in its enlarged
upper bound. It does not prove communication or remove the source
multiplier.

Complete inputs read: CSF34 81ba8d72b1a4331dff7231a3aefae36a21e50bbf
and independent audit a3149f281aae8c7dae053925148e3260d8c2b35f;
FHC34 4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82; NCT34
f6ff021fb7d7ac2ba80c854f20a017efb73dee67 and own audit
c61f43a3c4af4d2ac224982ad2e40f6d8230f18e; GST/TGS's finite
vector-penalty construction; literal ZBU32
13364903477669cc33c67f721b252a011b191c57.

## 1. One extra resource with a uniform strict reference margin

Keep CSF's physical horizon T, h(t)=T-t+epsilon, fixed b<ell,
full nonnegative heights F_i=H_i+P, and actual height stop M0.
The same frozen actual flow defines

    E(t), phi_i=P_h T_i, c=sum_i r_i delta^2 phi_i,
    b_F=sum_i r_i delta^2F_i,
    J_q=int_0^T C_(q-b)dt.

On hard cores r_i is the pure colour indicator. For every
candidate flow supported in these fixed height domains,
the native classifier and NCT's negative-part estimate give

    (1/2)int_0^T int mu int c_- nu
                  <=C int_0^T E(t)/h(t)dt<=B_0/Lambda,     (N1)

after choosing a fixed B_0>0 large enough. These constants
are independent of U, epsilon, and the candidate flow.
For the reference k_bar in [ell,Lambda],

    N_ref:=(1/2)int mu int k_bar c_- nu <=B_0.               (N2)

The source domains and M0 were fixed using the original
full-height budget, so this is not a bound inferred only
after the new optimization.

Besides CSF's complete literal source constraint C_F(q)<=d,
declare the additional global resource

    N_q:=(1/2)int_0^T int mu int q c_- nu <=B,
    B=2B_0+1.                                             (N3)

It bounds the ACTUAL negative complete coefficient.
It is not a redefinition of the signed objective.
The reference k_bar has a strict margin at least B_0+1
in N3 and margin at least d/2 in the full source constraint,
once its literal exterior source has been made <=d/2.

The finite-stage two-constraint penalty is the TGS vector
version of GST. The new coefficient c_- is a Lipschitz
function of c; at fixed positive age, output padding and
cutoffs it has the same integrated rate continuity.
The positive compact mild-map construction therefore
produces an actual common state-only row. This is a NEW
law, not a constraint retrospectively imposed on CSF's law.
Both violations and the optimization error are retained
until their declared finite-stage limits.

## 2. Exact two-multiplier dual and uniform budgets

At the actual frozen flow let tau,s>=0 be the dual
multipliers for C_F(q)<=d and N_q<=B, respectively.
For controlled marks in A put

    R=c-tau b_F-s c_-.

The exact constrained value is

    D=J_ref+inf_(tau,s>=0){
       tau(d-C_ref)+s(B-N_ref)
       +(1/2)int mu int_A
          [(U-k)R_+ +(k-ell)R_-]nu dt}.                    (N4)

All exterior terms are included in C_ref,N_ref,J_ref;
outside A the row is the fixed ell baseline. Both
strict reference margins are positive. The dual is
coercive in tau,s, so a minimizer exists. The ordinary
finite-measure convex dual argument applies at a finite
annulus, including null coefficient directions. One may
also derive it by the same finite vector penalty limit.

Write S for the nonnegative support integral in N4.
The actual selector has J_q>=D-eta_stage. CSF's endpoint
identity and the original-reference lower bound give

    (ell-b)int A_0 +(d/2)tau+(B_0+1)s+S+E(0)
       <=E(T)+D_sink+C Lambda Bulk+eta_stage.              (N5)

Therefore

    int A_0+tau+s+S<=C,                                    (N6)

uniformly in U and epsilon after the finite-stage errors.
The fixed sink and fine choices still force D<=-c_initial/2.
The added resource does not change the full-height
source/sink calculation.

## 3. The height multiplier still has a positive lower bound

For clarity the NCT small-mark comparison is reconstructed
for the graph h=T-t+epsilon. The negative test estimate is

    (delta^2_w phi_i)_-
       <=C phi_i min(1,|w|^2 h^(-2/sigma)).

Since E<=C_M0 h for h in the fixed bounded range, integration
over t (equivalently over h) gives

    int mu int_(|w|<rho)c_- nu dt<=C_M0 Omega_sigma(rho),    (N7)

with Omega_sigma equal to rho^sigma for sigma<1,
rho(1+|log rho|) for sigma=1, and rho^(2-sigma) for sigma>1.

Test the dual support using q=k on small controlled marks
and q=ell on large controlled marks. This trial row never
exceeds k_bar, so N_trial<=N_ref. Hence its entire s
contribution is at least s(B-N_ref)>=0 and can be dropped.
The same full-height estimate delta^2F_I>=-2M0 used in NCT
then yields

    D(tau,s)>=-C Omega_sigma(rho)-C tau M0 rho^-sigma.      (N8)

The literal exterior source stays in the positive
allowance margin. Optimizing rho as in NCT proves

    tau>=tau_*>0                                          (N9)

at a fixed negative dual value. This is uniform in
epsilon and U. The extra current-resource multiplier
does not replace or erase this source multiplier.

## 4. Near-optimality controls the ACTUAL row support gap

Let v_F,v_N be the nonnegative finite constraint
violations. At the minimizing tau,s, define

    Gap=(1/2)int mu int_A {
          (U-q)R_+ +(q-ell)R_-}nu dt >=0.

The exact dual identity is

    D-J_q=tau(d-C_F(q))+s(B-N_q)+Gap.

Since J_q>=D-eta_stage and the multipliers are bounded,

    Gap<=eta_stage+tau v_F+s v_N=o_stage(1).                (N10)

Thus no identification of the penalty multiplier with
the exact dual minimizer is needed.

The support integral S bounds U int R_+ and ell int R_-
up to fixed structural factors: U/(U-Lambda) is uniformly
bounded for U>=Lambda+ell, and k-ell>=lambda-ell.
Using N10 on the negative branch gives

    (1/2)int mu int_A q|R|nu dt<=C S+Gap<=C.                (N11)

This is stronger than an unweighted bound for |R|.
It uses the actual near-optimal row, not an arbitrary
admissible row tested at its flow.

## 5. Actual complete current and actual height curvature

By the new resource and the elementary signed identity,

    (1/2)int mu int q|c|nu dt
      =(1/2)int mu int q c nu dt+2N_q
      =J_q+b int A_0+2N_q<=C.                             (N12)

The endpoint identity bounds J_q from above; its lower
bound is unnecessary for this upper estimate. The
nonnegative left side is thus uniformly bounded.

On a pure live source,

    tau delta^2F_I=c-s c_--R.

Combine N6,N9,N11,N12 and N3 to obtain

    int_0^T int live_mu int_A
                    q |delta^2_w F_I|nu dt<=C.              (N13)

There is no factor U in C. Complete the mark integral
by retaining the exterior absolute-height curvature
debt and then removing it in the fixed-classical
compact-source order. At fixed epsilon the coefficient
also has a uniform integrable mark envelope. Thus N13
has a legitimate full-original-mark version.

## 6. Material variation and a restored own-height birth budget

The literal ZBU field supplies an ABSOLUTE original
source bound on the source compact, not just an upper
bound: ZBU5 bounds the raw residual absolutely, ZBU4
bounds the barrier's material derivative and complete
stable curvature, and the cutoff contribution is
small at the classical stage. The added P has the
same property. Hence

    |(T+L_k)F_i|<=A_hat+epsilon_stage.                      (N14)

Because k<=Lambda and q>=ell, N13 implies

    int_0^T E[1_live |T F_I|]dt<=C,
    int_0^T E[1_live |(T+L_q)F_I|]dt<=C.                   (N15)

These are actual source occupation statements. They
do not bound a source derivative at arbitrary receivers.

For any smooth capped inverse power

    G(F)=(1+theta rho_M(F))^-p,
    0<p<=1, rho_M increasing concave, |G'|<=p theta,

the actual stopped chain, with the true height-killing
jump included, gives the nonnegative own-height birth

    B_G=E int_0^tau_I int q D_G(F_I',F_I)nu dt
         <=1-E G(F_initial)
              +p theta int_0^T E[1_live |(T+L_q)F_I|]dt
         <=o_stage(1)+C p theta.                          (N16)

The exact own entrance height tends to zero. This is
one G(F_I) per labelled cohort, summed on its actual
source measure. It is not an unproved BOTH-field
budget on the uncoloured carrier. All cap concavity
belongs to D_G and is favorable.

Thus the extra reference-feasible current resource
restores an actual-q native regularization budget with
constants independent of U. The law is still constrained
by a positive source multiplier and by s.

## 7. What remains unproved

The contact residual is now
c-tau delta^2F_I-s c_-, not the original FHC residual.
Its additional multiplier must remain in any later
contact or source comparison. The bound on actual
paired height curvature does not imply a velocity
density, a bound for arbitrary first increments, or
uniform tightness of the high-activity phase paths.

In particular N16 does not by itself pay the complete
uncoloured passive current. The remaining task is to
use this matched actual-row curvature/birth information
in a lawful receiving or kinetic regularization.
No source-feasibility claim for the unconstrained
Young trial row is inferred.

