# Recovered proof: buffered own-output posterior row comparison

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **BPR37-R**.
Status: complete reconstructed proof record after executor loss. This is
NEW text, not an exact-byte restoration of BPR37. Independent review of
these new bytes is required before assigning them the old audit verdict.

## 0. Recovery provenance

The unavailable original file was
`repair_buffered_own_output_posterior_row_comparison.md`, frozen Git blob
`4cb591b459d2d8eb031f1208ab94d684a7795f5b`. Its earlier metadata draft
was preserved locally before correction. The root independently read
and audited the frozen original in
`root_audit_buffered_own_output_posterior_repair.md`, original audit hash
`35e267a082d8bbc284ab5c4d886a125829afe239`. The execution environment
became unavailable on 23 November at about 15:34 UTC before these
post-milestone files were published. The original proof text was also
outside this agent's retained context. This reconstruction uses the
retained detailed derivation and rechecks the argument below. It does
not claim that its hash, wording or exact-source audit equals BPR37.

## 1. Same original power objective and native law

This result concerns the ORIGINAL VSL power law, not the later linear
cap or quadratic Moreau law. Use VSL37 version 2,
`2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`. Its fields are
`v_i=u_i^alpha`, with alpha>=max(2,Q_PBO), disjoint supports,
`0<=u_i,v_i<=1`, and the actual source inequality

    A_q v_i>=-alpha C_cap/H-eta_p
                         +delta_v J_i+rho_v B_i^chain. (R1)

Every J_i and B_i includes all true receiving marks. Use a fixed native
classical stage and closed positive elapsed-time and positive observer-
age bands, with `Gamma=p Sigma`, Sigma in a fixed compact positive band.
The native stage is fixed before p, as permitted by NPR37's exact
coarse entrance factorization. Its Hopf--Lax source is
`potential_native_polynomial_base_and_hopf_lax_rates.md`, exact
`f4f9911ab892b00430116eb2e4d469c0ef4f462a`, independently audited at
`05ec776382e8ff35afef634583b3c8425895919e`.

At a slice put

    P=K mu, A_i=K(v_i^m mu), R_i=A_i/P, m=2/p,
    J_i^obs=K(R_i^p), B_i^obs=K(R_i^(p-1)),
    C_i=v_i^m B_i^obs,
    Psi=sum_i[(1-p)J_i^obs+p C_i],
    pi_i=2v_i^(m-1)B_i^obs.                           (R2)

The superscript obs separates Gaussian quantities from native source
curvature. The total material-price bound is `int pi_i dmu<=2M` for
each slot, by conditional Holder. No pointwise price bound is assumed.

The actual row is reconstructed for each honest eta_p>0 by VSL/SLO,
using R1 and this same power objective. A previously selected zero-
buffer law is not silently reused.

## 2. Own-output approximate feasibility and honest reference mixing

BPS37, `challenge_base_posterior_approximate_source_feasibility.md`,
exact `a9222b89189df8ed8c60e776dec5601e64571eb4`, gives the OWN-OUTPUT
row

    q_b(z,w)=K(q(.,w)mu)(z)/P(z).                     (R3)

It is even, remains in the physical box and violates each original
native source inequality at its OWN phase z by at most eps_p->0.
One may take the fixed-stage error

    eps_p=omega_Y(r_p)+C r_p^(1-sigma/2)+C p^B,
    r_p=D sqrt(p log(1/p)),                           (R4)

with a sufficiently large fixed D. This uses native polynomial mass
lower bounds for the actual base posterior, bounded native jets and
the full stable paired-curvature modulus. It is not a statement about
a colored Euler-transported row at a different sending phase.

Choose eta_p->0 with eps_p/eta_p->0, for example
`eta_p=sqrt(eps_p)+p`. The original strict reference, after taking the
legal finite-annulus errors smaller than a fixed fraction of eta_p,
has scalar source slack at least `m_p>=eta_p/2`. This is a genuine
extra source allowance already present in R1, not an unaccounted error.

At an active source write `d=delta_w^2(1-v_i)`, let c_z be the actual
capacity, and put `r_b=q_b-a`, `r_0=q_ref-a`. Then

    c_z-int r_b d>=-eps_p,
    c_z-int r_0 d>=m_p.                               (R5)

With

    t_p=eps_p/(m_p+eps_p),
    r_cmp=(1-t_p)r_b+t_p r_0,                         (R6)

the comparison row is exactly feasible, stays in the same box and is
even. The reference and all source curvatures use the original actual
prior. Outside both native active supports the source constraints are
automatic and no repair is required.

## 3. The signed source price cancels against the actual mixed slack

Let A(z,w)=delta_w^2 Psi(z) be the FULL original raw coefficient on a
finite symmetric annulus. The actual optimizer has value

    V(c_z)=max_(0<=r<=Q, int r d<=c_z) int r A.

For the nonnegative active material price pi=pi_i, define the completed
row value `E(r)=int r(A+pi d)`. Actual optimality and R6 give

    pi c_z+V(c_z)
       >=(1-t_p)E(r_b)+t_p E(r_0)
          +pi[(1-t_p)(c_z-int r_b d)+t_p(c_z-int r_0 d)]
       >=(1-t_p)E(r_b)+t_p E(r_0).                   (R7)

The last bracket is nonnegative by R5--R6. This is the exact signed
pi*c identity; it does not omit a negative source capacity. In
particular no estimate of a raw dual multiplier lambda is used.
The comparison is on the law that actually optimizes R2 with R1.

To use R7 it remains to bound the negative completed reference current
uniformly in p at this fixed native stage. The next section supplies
that bound. It is intentionally not a uniform-in-stage theorem.

## 4. Fixed-stage completed reference current is uniformly bounded below

There is a constant C_stage, independent of p and eta_p, such that

    int E(r_0)dmu>=-C_stage M.                        (R8)

First consider the passive Gaussian base. NPR gives on every fixed
output compact

    R_i(y)^p=E_i(y)+O_stage(p log(1/p)),
    E_i(y)=exp[-I_i(y)],
    I_i(y)=inf_z{ -2alpha log u_i(z)
                              +|y-z|_(Sigma^-1)^2/2}. (R9)

The function E_i is the supremum of the nonnegative bounded Gaussian
bumps `u_i(z)^(2alpha) exp[-|y-z|_(Sigma^-1)^2/2]`. Each bump has
Hessian bounded below by `-Sigma^-1`, and hence E_i is globally
semiconvex with that same lower bound. Its Gaussian convolution has
the same lower curvature and is bounded by one. Therefore its full
stable negative current against any bounded row is uniformly bounded.

On a compact neighborhood of the native sending support, the
convolution of the R9 error has size O_stage(p log(1/p)) and physical
second derivatives O_stage(log(1/p)). Gaussian output tails outside a
larger fixed neighborhood are exponentially small in 1/p. The stable
core integral of this error is consequently bounded by

    C_stage p^(1-sigma/2)log(1/p),                    (R10)

using `min(p log(1/p), |w|^2 log(1/p))`. Large marks leaving the fixed
neighborhood have finite stable mass and the globally bounded base
tests cost at most C_stage there. Thus the full negative paired base
current is bounded by C_stage M, uniformly for small p.

For the colored scalar note that, where u_i(z)>0,

    log C_i=m log v_i+log B_i^obs.

Gaussian convolution gives `D_L^2 log B_i^obs>=-C/p`, and native
physical regularity gives `D_L^2 log v_i>=-C_stage/u_i^2` while u_i
stays comparable to its source value. On a physical ball of radius
c_stage*u_i(z) the full logarithmic lower bound is therefore
`-C_stage/(p u_i(z)^2)`. Pairing before taking a negative part yields

    int [p delta_w^2 C_i(z)]_-nu(dw)/2
              <=C_stage p^(1-sigma/2) C_i(z)u_i(z)^(-sigma). (R11)

Outside that local ball use nonnegativity of C_i at both receivers,
which is covered by the same right side after increasing C_stage.
Since `C_i=(pi_i/2)u_i^alpha` and alpha>=sigma,

    int C_i u_i^(-sigma)dmu<=int pi_i dmu/2<=M.       (R12)

At u_i=0 the sending C_i vanishes and the colored paired increment
is nonnegative. Thus no source cutoff is needed in R11--R12.

Finally the native curvature coefficient in E(r_0) has absolute
integral at most `Q_0 pi_i J_(v_i)`. The fixed native stage has a
finite global bound on this full J_(v_i), since its physical second
derivatives and its bounded tails are controlled. Integrating pi_i
uses its honest total bound 2M. Combining this observation with the
base estimate and R11--R12 proves R8. Every full receiving tail and
both color births remain; no positive divergent frozen term has
been subtracted from an infinite negative term.

## 5. Result on the actual law and its precise limit

Integrating R7 and using R8 gives

    int[pi c_z+V(c_z)]dmu
      >=(1-t_p)int E(r_b)dmu-C_stage M t_p.           (R13)

The same statement first holds on common finite annuli and then
passes by the actual full-current integrability and native tail
interfaces. As t_p<=2eps_p/eta_p->0, the reference debit vanishes.
The honest source forcing eta_p also vanishes in its own total-price
ledger. The positive physical floor, literal deterministic covariance
copy and original baseline variation are not altered or spent in
this comparison.

R13 pays the repair of the OWN-OUTPUT row R3. It does not pay a
transported colored row `E_(rho_z) q_b(Y,w)` at its original source,
and it does not turn q_b evaluated at a source into the genuine
output/base-source triple. A source-dependent row must not be moved
through Gaussian convolution without its exact weights. Those were
and remain the subsequent comparison problem.

The proof is fixed-stage and uses the OLD native power source in R2.
In particular R9--R12 cannot be silently applied to the auxiliary
optimized s of the later Moreau objective. This recovered note makes
no such transfer and no claim of a complete unrestricted current.
