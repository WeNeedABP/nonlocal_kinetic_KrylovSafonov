# The coupled cost square in the actual observation ledger

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **CQS**, version 1.
Status: exact signed cancellation for one concrete candidate coupling.
This is not a no-go theorem for all signed-current methods. RKR10 is OPEN.

FQI/FQD supply a real negative complete cost square. This note tests
whether adding that potential to the conditional-variance field ledger
creates an additional favorable term in the ORIGINAL observation. In
the natural total-variance coupling, the same square appears with the
opposite sign and cancels exactly. The cost forcing and actual terminal
reaction remain. This identifies the required new input more precisely.

## 1. One experiment, two common costs, no new native population

Fix the SAME actual IRA experiment N from RBE, with original physical
population, immutable bit I, original posterior u=P_N(I=1|F), full q,
and positive finite prefix. Let k_0,k_1 be one common pair of costs,
for example FQD's discounted pair. Put

    S=k_0+k_1>0,       f=k_0/S,
    Psi(k)=k_0 k_1/S=S f(1-f).                       (CQS1)

Use a different letter f here for the common scalar field, to distinguish
it from the observed focal point F. Disintegrate the same N over F and
define cost-weighted output densities

    q_i(F)=int k_i dN(. ,F),
    p_S=q_0+q_1,       r_*=q_0/p_S.                  (CQS2)

These are algebraic weighted densities; they are not asserted to be
the native colors of another controlled law. At p_S=0 all integrands
are set to zero. On the original support with S>0 this convention is
consistent.

The exact weighted total-variance identity is

    R_cost:=int q_0 q_1/p_S dF
       =E_N Psi(k)+V_cost,
    V_cost:=E_N[S(f-r_*(F))^2].                      (CQS3)

Indeed both sides expand to int q_0-int q_0^2/p_S. For FQD, S in [1,4]
and S-1<=2k_I. Hence the cost vector differs from (I,1-I) by at most
C k_I, and

    |R_cost-R|+|V_cost-R|<=C E_N k_I.                (CQS4)

The Lipschitz bound |partial_i Psi|<=1 justifies the first comparison;
E_N Psi<=E_N k_I gives the second. This is a value comparison only.

## 2. The complete fixed-output generator and its full square

Let D_K=D_(gK) be RBE's conservative fixed-output bridge generator, and
let its actual potential be

    ell=ell_0+Y.grad log k(W)/tau-1/(tau z).          (CQS5)

All derivatives below are at the SAME fixed F (and fixed latent Gaussian
sample), with the same full physical receiving states. For any test H,
the weak observation ledger is

    d E_N H/dt=E_N[D_K H+ell H]+S_N[H],              (CQS6)

where S_N is the literal source functional. Its signed exit counterpart
must be retained for a killed realization. In the source-free conservative
continuation S_N=0. Formula CQS6 includes the physical/time transport of
H; it is not a receiver T_W substitution.

Homogeneity and the exact concave remainder from FQI give

    D_K Psi
      =(1-f)^2 D_K k_0+f^2 D_K k_1-D_K^cost,
    D_K^cost=int Q^(gK)(w)S(v+w)[Delta_w f]^2nu(dw).
                                                               (CQS7)

The notation D_K^cost denotes a nonnegative quadratic form, not the
operator acting on another function. It contains ALL marks. In particular
it is the bridge-weighted square, including the receiving K ratio.

Writing D_K=D_Q+C_K does not leave an extra native square available.
The exact corresponding chain rule is

    C_K Psi
      =(1-f)^2 C_K k_0+f^2 C_K k_1
        -int (Q^(gK)-Q)(w)S(v+w)[Delta_w f]^2nu(dw).  (CQS8)

The last signed form is essential. Together with FQI/FQD's native
square it gives exactly CQS7. No sign is imposed on Q^(gK)-Q.

## 3. The opposite square in weighted conditional variance

At each output, differentiate Psi(q_0,q_1). Since its derivatives are
(1-r_*)^2 and r_*^2, CQS6 yields

    d R_cost/dt
      =E_N[(1-r_*)^2 D_K k_0+r_*^2 D_K k_1]
        +E_N[ell L_*]+S_N[L_*],
    L_*=(1-r_*)^2 k_0+r_*^2 k_1
          =Psi(k)+S(f-r_*)^2.                        (CQS9)

The derivative of the optimized output r_* is absent because it is
centered by definition. Subtracting the exact derivative of E_N Psi
from CQS9 gives

    d V_cost/dt
      =E_N[((1-r_*)^2-(1-f)^2)D_K k_0
                              +(r_*^2-f^2)D_K k_1]
        +E_N D_K^cost
        +E_N[ell S(f-r_*)^2]
        +S_N[S(f-r_*)^2].                            (CQS10)

Thus E_N Psi has the negative complete square -D_K^cost, and V_cost
has the identical positive complete square +D_K^cost. They cancel
EXACTLY in their sum R_cost, including every K-ratio receiving mark.
There is no additional physical dissipation left by this particular
coupling. The nonnegative square in FQI/FQD remains a useful separate
estimate, but it cannot also be counted as an independent gain after
forming CQS3.

## 4. Keeping the original posterior does not avoid this cancellation

If one keeps the original u rather than refitting r_*, define

    R_cost[u]=E_N[(1-u)^2 k_0+u^2 k_1]
             =E_N Psi+E_N[S(f-u)^2].                 (CQS11)

Its exact derivative is CQS9 with r_* replaced by u, together with
the real posterior-variation term

    2 int p_S(F)[u(F)-r_*(F)] partial_t u(F)dF.       (CQS12)

The same complete square still cancels between the two terms in
CQS11. At fixed positive prefix one may estimate CQS12 by already
established fixed-floor centering methods, with their actual constants
and native errors. Lack of a uniform-in-prefix bound is not asserted
to be a generic impossibility. Paying CQS12 does not restore a square
which has canceled algebraically in CQS11.

## 5. What actually remains for the discounted and sliding costs

For FQD, insert D_Q k_i=kappa(k_i-c_i) into CQS9 and retain C_K k_i.
The native part is exactly

    kappa R_cost
      -kappa E_N[(1-r_*)^2 c_0+r_*^2 c_1].           (CQS13)

The rest consists of the COMPLETE K commutator, ell L_*, and the actual
source. The positive reproduction term and negative current-cost term
must both be retained. In the formal exactly classified state
k=(I,1-I), c=(I,1-I), they are equal and cancel; the potential term is
precisely the original risk potential. This calibration is algebraic,
not a construction of a new native law.

For FQI's sliding costs the corresponding substitution retains both
the current cost and K times the genuinely transported future edge,
with their parent output test. The cancellation of the square in
CQS3 is unchanged. It does not permit refitting the edge at its future
time or deleting its actual order-one critical budget.

Most importantly, CQS5 still contains

    E_N[Y.grad log k(W) L_*]/tau.                    (CQS14)

Replacing L_* by the original (I-u)^2, when justified at a fixed prefix,
returns the original terminal-ground reaction. Neither the exact
complete-square cancellation nor the small native work of FQD gives
that reaction a new sign. A useful further argument must exploit a
paid relation involving the actual cost forcing, the receiver geometry,
or another native current identity. Merely adding the coupled Psi
potential to its own weighted conditional variance supplies none.

All identities may first be read at the native smooth finite-cutoff
stage. Bounded positive S on the chosen finite prefix, the established
full square estimates, and the same weak observation passage as RBE
justify their extended-generator interpretation. Actual sources, exit
faces, and endpoints are retained throughout; no trace is inferred
from an unweighted occupation estimate.

Exact dependencies: FQI `b570444daa55b2a21c67dd04c8352c2f208379bd`;
FQD `834794b5fbccbc9cbbbdeb2419350f36be25e709`;
RBE `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6`;
RHP `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`;
BPE `fcc65e5000e0d47176c1fce4d91e63c2e34b8898`.

Provenance: /root requested a direct test of whether the new coupled
Psi square adds an independent favorable term in the actual current.
The full bridge and source calculation above was derived here. Its
scope is this exact natural total-variance coupling, not all possible
future signed tests of RKR10.
