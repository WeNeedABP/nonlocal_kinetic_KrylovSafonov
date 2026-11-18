# Independent audit of the exact shared receiving/output surpluses

Date: 18 November 2026 UTC. Reviewer: `/root/alternative`.
Candidate: **NPS31 version 2**,
`../notes/native_shared_receiving_output_entropy_surpluses.md`,
blob `87b9882d9ab2856a3018073cb36517b88e208382`.
Verdict: **NO_GAP_FOUND**, at the stated refinement of the conditional
NPR31 and EMB31 currents. No covariance sign is established.

The entire version 1 was read, and the version 2 horizon clarification
was inspected in the actual saved file. The parent NPR31 v2 and EMB31
v1 current proofs were independently reconstructed earlier in this
window. This review checks the new exact remainders and their allocation
without changing the law or spending another copy/source square.

## 1. Power feature

Set `a=m/(m+1)`, `b=1/(m+1)`, `J=B^a(B')^b`, and
`s_*=(B/B')^a`. Then `B's_*=B s_*^(-1/m)=J`. Substitution into
`B'(s-1)+mB(s^(-1/m)-1)` gives NPS1 exactly. The scalar remainder
is nonnegative and keeps the one actual receiver ratio.

With the same sender output density `g`, the identity

    integral g beta^a(beta')^b
                 =J integral pi^a(pi')^b

gives the exact Jensen gap NPS2. Integrating the pointwise scalar
identity over that same `g` proves both forms of NPS3. There is no
independent outputwise choice of the physical receiver.

The two lower bounds in NPS4 reduce respectively to

    m x^(-2/m)+2x>=m+2,
    t+2m t^(-1/(2m))>=1+2m,

whose minima occur at one. For `a<=1/2`, concavity of `t^(2a)` gives
`a x+(1-a)y-x^a y^(1-a)>=a(sqrt(x)-sqrt(y))^2`. Integration yields
NPS5 with coefficient `(m+1)a=m`. The nonnegative limiting conventions
at a vanished source mass are compatible with these homogeneous formulas.

The physical source/product algebra in NPR first subtracts precisely
the output integral of `D_m`. Restoring the two exact gaps therefore
adds `P_m` while keeping the previously allocated deformed physical
square and native curvature. At `s=1`, the combined gap equals the
discarded output debit, correctly restoring the full physical square
before its ordinary copy allocation. It does not create an extra
source for a constant feature.

## 2. Exponential feature with the mass term

Write `bar a=tau B`, `bar c=tau B+B'-B`. The scalar expression is
`bar c(s-1)-bar a log s`. Expanding the right side of NPS7 gives
this exact expression, with minimizer `s_*=bar a/bar c`.

The logarithmic sum identity reads

    integral g a_y log(a_y/c_y)
       -bar a log(bar a/bar c)
          =bar a KL(pi_a||pi_c),

because the affine mass terms cancel. This proves NPS8. Expanding
`integral g a_y Phi(s c_y/a_y)` gives NPS9 exactly. The allocation
uses only EMB's already spent `tau=1/2` source part; the separately
retained half of the original exponential source is untouched.

Here `a_y=(16+beta_i)/2` and `c_y=a_y+delta beta_i`.
Thus `7/8<=c_y/a_y<=9/8`. The KL between the normalized output
probabilities is the Jensen gap of minus logarithm under `pi_a`.
Its second derivative is at least `(9/8)^(-2)` on this interval,
proving the variance lower bound NPS10 with the stated factor one half.
The Hellinger lower bound for `Phi` follows from
`2(sqrt(t)-1-log(sqrt(t)))>=0`.

Restoring this nonnegative exact remainder in EMB gives NPS11.
The coefficient calculation also leaves `33/56-1/2=5/56` of the
physical square if desired. The true exits and mass-offset face
comparison are the identical ones already audited in EMB.

## 3. Shared horizons and exact no-double-counting convention

At a fixed physical sender and mark, both `h` and `s` are independent
of the observer horizon. A finite positive horizon mixture is therefore
one legitimate probability kernel on `(T,y)`. KL chain rule gives NPS12.
If `a_T,c_T` denote the horizonwise source/output masses, direct expansion
also gives

    integral a_T Phi(s c_T/a_T)domega(T)
      =bar a Phi(s bar c/bar a)
                  +bar a KL(pi_a^T||pi_c^T).

Thus the displayed horizon KL is a newly exposed part of the SAME
horizon-averaged surplus. It is not additive on top of an already
retained average of `R_infty`. Version 2 states this distinction
explicitly, as requested during review. The same aggregation algebra
applies to the homogeneous power identity.

This step is at fixed physical time. It neither differentiates the
horizon mask nor removes its physical faces; the original domain must
be used when integrating the complete current. The finite-annulus and
positive-floor identities, followed by the parent nonnegative source
passage, retain the same original receiving integrability and true-box
chronology.

## Remaining obligation

These exact refinements quantify disagreement between the one physical
receiver ratio and its output/horizon preferences. They may be used
alongside the previously retained square and native curvature. They
do not themselves control the signed spatial coefficient covariance,
and a constant feature reduces to the original physical current.
The unrestricted target therefore remains unresolved.
