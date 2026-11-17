# Source audit of the cylindrical decoder and native weights

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: CND27 v1, blob a64fda4bf5d813f7ed95939d765c8e61668fed9f
VERDICT: GAP_FOUND
GAP: CND10 assumed one fixed compact spatial first-source support and
 claimed spatial path tails for every p<D+2sigma. The exact native
 first-source construction supplies no such fixed spatial gate.

REPAIRED_CANDIDATE_VERSION: CND27 v2,
 blob 929f7ebcc6d3a08ad7717d2ee37833c478fc3635
VERDICT: NO_GAP_FOUND
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker full source audit.
 The reviewer identified the missing source assumption and discussed
 the small-tail repair with the author, then checked the frozen v2.
SCOPE_CHECKED_AND_NOT_CHECKED: Exact lift/decoder convergence, native
 first-source chronology, counted and recent weights, full-law smooth
 future reward, sharp projected decoder modulus, and PFF fine interface.
 No coarse communication, boundary estimate, or target theorem checked.
```

The v1 is preserved byte-exact in the candidate's versions directory.
This is a written mathematical review, not formal verification. Its
NO_GAP_FOUND status for v2 is conditional on the explicitly inherited
CPB/GSM/NLA realization inputs, whose actual statements were read.

## 1. What failed in version 1

DCA1 and FPC3 select the first genuine product mark using an incoming
velocity multiplier. They do not restrict its sender X to a fixed
compact set. FPC7 expressly derives only inherited small spatial
moments for the source measure. NLA's gray/box gate retains the original
box whose radius grows with the classical index. Neither that gate
nor compactness of the ORIGINAL initial phase implies compactness of
the later first-source position.

Consequently v1's estimate

    sup_(S<=t<=H)|X_t|<=C+H sup_(S<=t<=H)|V_t|

has an unproved constant in place of |X_S|. NML improves postbirth
velocity moments because its initial receiver is tilted to eta; it
does not tilt away the already accumulated spatial displacement before
the source. The arbitrary p<D+2sigma spatial tail in v1 was therefore
unsupported. This was a source-interface error, not a counterexample
to the cylindrical decoder conclusion.

## 2. Version 2 repairs exactly the needed tightness

The original tagged phase starts in a fixed compact set. Under the
complete original even row, split jumps at R/4, pay the large-mark
count by C R^(-sigma), and use Doob on the remaining compensated
martingale with second moment C R^(2-sigma). Original evenness removes
the annular compensation drift. This is NML5--8's proof with compact
initial velocity and gives uniform original velocity and spatial
supremum tails on a finite strip; every weaker p<sigma is sufficient.

Selecting one actual FIRST source is an event of multiplicity at most
one. Its position X_S is an original path position. Dividing by the
ONE structurally positive total source mass preserves the small-tail
bound. Changing the independent receiver r to eta at that birth leaves
the spatial/birth/bit marginal unchanged: the subsequent exact natural
likelihood has conditional mass one at every true source record.

After birth, the exact path identity is

    sup_(S<=t<=H)|X_t|
       <=|X_S|+H sup_(S<=t<=H)|V_t|.

The first term has the original small spatial tail and the second has
NML's stronger natural tail. Their union bound proves v2 CND10 for
0<p<sigma. No bound after normalizing arbitrary tiny birth fibers is
used or claimed. The constant-rate reset count has bounded second
moment on the fixed strip. Cauchy--Schwarz therefore pays the count
times the spatial-tail event without an independence assertion.

For a fixed spatial core, local uniform convergence of the clipped
classical profiles, followed by the eta velocity-tail cutoff, proves
e_j(R)->0. The bound

    E[(1+N_H) sup_t |theta_(D,j)(t,X_t)-theta_alpha(t,PX_t)|]
       <=C e_j(R)+C_p R^(-p/2)

is consequently valid. First send j to infinity at fixed alpha,R,
then R to infinity. This establishes convergence under every actual
classical natural law without passing those laws to a limit. The
spatial tail exponent need not be improved.

## 3. Exact first-source and counted chronology

NLA explicitly chooses r0=r when the seeded natural product interface
is used. Its source is a genuine original first event, with the actual
receiving value, observed S and immutable I retained. Postbirth
nonnegative integrals restrict an original whole-path integral with
multiplicity at most one. The postbirth count is dominated by the
whole-path marked count before transformation. The total normalization
is structural, and both colors survive on the declared birth strip.

The natural transform keeps the endpoint g(V_t) in the receiver-fidelity
estimate and converts the full product mark to the constant-rate eta
reset. The NLA bound read and used is precisely

    E int_S^H (1+N_t)|theta_(D,j)(t,X_t)-I|dt
       <=C alpha+o_j(1).

CND's decoder-convergence error may be added to this nonnegative
integral. A later reset, last reset, or future event is never substituted
for S. All physical future paths, true exits and receiving tails remain.

For recent weighting, NLA's actual seeded shot weight obeys pathwise
int_0^A L_h(c)dc<=h+N_H/a_*. Multiplication by the SAME decoder-difference
supremum therefore gives convergence uniformly in h after integrating
ages. It does not yield an instantaneous-in-age estimate. CND retains
this distinction.

## 4. Cylindrical profile and exact sharp modulus

NML's lift is an exact original equation lift, with fixed dimension and
the stated ellipticity constants. Coordinate projection is nonexpanding
for STF's same-time gauge. Galilean shifts and dilations preserve
dependence on (t,PX,PV); a mixing rotation is unnecessary. At a normalized
unit contact, sharpness forces projected distance one as well. Full-D
phase cutoffs may break cylindricity, but their local uniform limit is
the lifted sharp profile, which is all the convergence proof uses.

The receiver marginal is obtained by integrating D-m velocities:

    int (1+|v|^2+|u|^2)^(-(D+sigma))du
       =C (1+|v|^2)^(-(D+m+2sigma)/2).

Its radial moment threshold is D+2sigma. At equal velocities the
same-time sharp bound yields the exact coefficient one in CND5.
For unequal times, STE's symmetric gauge is at most
C_sigma(1+|v|)^(1/(1+sigma)) l^(1/(1+sigma)) when l<=1.
Integrating its alpha power costs 1+C alpha: the integrand equals one
at alpha=0, and its alpha derivative is dominated by one fixed
integrable polynomial times log(2+|v|). This uses the full marginal
tail and does not omit a receiving error. STE's own 1+C alpha factor
can be absorbed in the same form.

## 5. New reward remains on the full actual law

The limiting cylindrical decoder is globally uniformly continuous on
the fixed time strip, so positive mollification after freezing time
endpoints gives global uniform approximation in [0,1]. The smooth
forcing theta_tilde(t,PX) belongs to every C_b^k phase class. NLA4
permits that class without compact support in dummy coordinates.
Its full non-even natural generator, canonical drift, and finite large
receiving row remain part of the classical backward construction.

Before the strictly later reward strip, U_j=E[Y_j|F_t] is the same-law
bounded harmonic field. Since I is binary and known in the filtration,
|U_j-I|=E[|Y_j-I||F_t] exactly. At each reward time the final count is
paid by E[N_H|F_t]=N_t+a_*(H-t), which uses the compensator, not
independence of future trajectories. Hence counted reward error remains
linear. Actual reset compensation, bounded-martingale jump squares,
and adapted-weight conditioning reproduce NLA's receiving, bracket,
and integrated recent estimates for this ONE new reward field.

U_j need not be cylindrical and no spatial modulus for it is claimed.
The cylindrical theta remains an admissible intercept decoder at the
partial observation; NLA23 compares live and immutable risks on that
same prior. PFF's separation/layer-cake fine argument therefore applies
with the original records and finite weights. Its conclusion remains
integrated in physical time and birth; no unproved time trace or
coarse face is inferred.

## 6. Sources actually inspected and remaining scope

Complete source texts were read for:

- CND27 v1 and v2, with hashes recorded above;
- CPB, `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
- GSM v2, `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`;
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, and its matching
  root audit `6b7015a0133bbf424508c04e403df55020babf74`;
- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`;
- FPC, `df7c59b45683c4dee3b570780eceb1469e283adc`;
- DCA, `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`, and ATF v2,
  `15015f764542b14e87e0093711fd5a06e06f51d1`;
- STF, `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`, and STE,
  `a1de247bcedcfc1a67087f94cacc7252ab3a76b2`;
- PFF26 v1, `de00abb3341dcbd4479ec8f2f1173e73bf87e4e5`.

The source-first weighted convergence is now justified. CND alone does
not supply the compact spatial birth premise of other notes. BAM27
separately removes that premise from conditional velocity moment
estimates by a birth-anchored positive-kernel comparison; it is a new
proof and has its own audit obligation. No missing communication,
coarse/fine amplification, or target regularity conclusion is promoted
by this review.
