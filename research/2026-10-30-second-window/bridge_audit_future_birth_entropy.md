# Independent audit: localized future-birth entropy bracket

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `root_future_birth_entropy_bracket.md`, frozen Git blob
`5f4c97e7bbf27c9abf7e7344d290810df59e35ac`.
Status: **NO GAP FOUND in FEB1--6 and their stated conditional scope.**

## FEBA1. General bounded positive supermartingale lemma

Let R=R_a+(M-M_a)-(D-D_a), with the hypotheses in FEB1: M true L2,
D continuous predictable increasing and integrable, 0<=R<=K, R_b=0.
Taking expectations gives m=E R_a=E(D_b-D_a), with 0<=m<=K.

For Phi_e(r)=(r+e)log(r+e)-e log e, the jump Ito formula has bounded
martingale integrands for fixed e. Therefore

    E A_e=-E Phi_e(R_a)+E integral Phi_e'(R_(s-))dD_s
          <=-Phi_e(m)+(1+log(K+e))m.

The sign of the drift term is positive on the right because the drift
of R is -dD. Jensen is applied to the initial value, and no lower
bound on R is needed. The stochastic integral has zero expectation:
its integrand is bounded on [0,K], and M is square integrable. The
drift integral is integrable by the bounded derivative and E D<infinity.

Both the continuous entropy bracket integrand 1/(R_-+e) and the
nonnegative jump Taylor remainder increase as e decreases. The latter
has the exact representation

    (y-x)^2 integral_0^1 (1-theta)/(x+theta(y-x)+e)dtheta.

Monotone convergence gives

    E A_Phi<=m[1+log(K/m)]<=K.

For K=0 or m=0 the process is identically zero in the relevant
supermartingale sense and the expression is interpreted as zero.
For positive K the last scalar function has derivative log(K/m)>=0
on (0,K]. Positive jumps out of zero are not silently assigned a
finite logarithm; their regularized Bregman cost would diverge and is
excluded by the proved finite expectation. The continuous compensator
assumption ensures Delta R=Delta M and is used as stated.

## FEBA2. Endpoint-posterior bridge comparison

At a retained actual jump, take incoming conditioning H containing
c=R_-, and use the actual permitted endpoint law p. Define
b(w)=E[R_post|H,W=w] and m=integral b p. The EWB energy is, by
homogeneity, exactly

    energy/2=integral Phi(b)p-Phi(m).

Conditional Jensen over the remaining endpoint information gives

    integral Phi(b)p-Phi(m)
       <=E[Phi(R_post)|H]-Phi(m)
       =E[D_Phi(R_post,c)|H]-D_Phi(m,c)
       <=E[D_Phi(R_post,c)|H].

The conditional mean m need not equal c. This is precisely why the
subtracted D_Phi(m,c) is retained in the verification. Applying the
same argument to Phi_e and decreasing e handles c=0. The finite
expected jump-entropy bound from FEBA1 pays the limit. Monotone sums
of actual jumps then yield total expected bridge energy <=2K.

The endpoint law condition matters: arbitrary future conditioning or
endpoint selection can change p and cannot reuse an unsupported
bounded-tilt bridge. For the permitted actual endpoint disintegrations,
SDR/UMR supply the required measurable versions and null-set coverage.
The comparison involves nonnormalized endpoint weights; no division by
an accepted probability appears. Gaussian observation and mixing can
only decrease matrix-inverse current energy by the convex matrix
perspective. Actual uniform bracket comparability supplies the stated
structural conversion to ordinary current energy.

A left-edge value m different from c does not disappear from a global
weighted state equation. FEB explicitly restricts its conclusion to
energy and requires that source/edge change to be retained. Likewise,
this argument does not identify a global source-free Doob family from
arbitrarily chosen local posterior bridges.

## FEBA3. Application to the physical future-birth remainder

TSC's ordinary-filtration remainder on [t-epsilon,t] satisfies

    dR_s^t=dM_s^(R,t)-e^(-(t-s)/h)a_s ds/h,
    0<=R_s^t<=a_max epsilon/h,
    R_t^t=0.

Its finite drift is bounded deterministically, and bounded R therefore
also makes the reconstructed martingale square integrable. All FEB1
hypotheses hold with K=a_max epsilon/h. Hence the full convex entropy
bracket costs at most a_max epsilon/h, and the specified endpoint
posterior bridge energies cost at most twice that. After division by
the strip width the scale is O(1/h).

This estimate controls a density-weighted entropy bracket directly;
it does not divide TSC's O(epsilon^2/h^2) quadratic bound by a possibly
small R. Its usefulness is therefore stronger than a naive L2 bound,
while its filtration scope remains exactly the ordinary physical one.

## FEBA4. Retained obligations

The complete-future-clock conditional remainder is a different
process with a random atom-count cap. No deterministic K transfer is
proved. Conditioning only on a disjoint non-A clock is a possible
route, but must retain finite A jumps and verify compensators and
left-edge sources before any rectangle calculation.

An entropy-current Young estimate still requires a positive Fisher
term in the same weak equation. The centered-increment history term,
the terminal spatial entropy edge, and the final DLG signed current
estimate are not consequences of FEB. The original target remains
unresolved.
