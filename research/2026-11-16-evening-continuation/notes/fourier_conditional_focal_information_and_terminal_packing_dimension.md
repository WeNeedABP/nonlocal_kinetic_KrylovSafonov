# Conditional focal information excludes countably box-small terminal sets

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: FCD26, version 1.
Status: auxiliary consequence of FCS26; independent audit requested.
The conditional-martingale upgrade was proposed by /root and derived
independently below. No density or overlap conclusion is included.

## 1. Precise statement

Use FCS26's existing conservative actual-law hypotheses, with full stable
bounds 0<lambda<=q<=Lambda, and put delta=lambda/Lambda. Work with the
canonical path filtration, or another filtration admitting the usual
regular conditional future laws. The stable bounds remain valid after
conditioning on any past deterministic time. Let T>0 be fixed.

If a bounded set E in R^d has upper box dimension strictly less than
delta d, then

    P(X_T in closure(E))=0.                              (FCD1)

Consequently the same holds for any Borel set contained in a countable
union of such bounded sets. In the countable upper-box definition of
packing dimension,

    dim_P E=inf_(E subset union_n E_n)
                    sup_n upper_dim_B(E_n),

where the covering sets E_n are bounded, this says

    P(X_T in E)>0  ==>  dim_P E>=delta d.                 (FCD2)

For FCD1 the closure has the same upper box dimension as E. In FCD2
one can therefore replace every covering set by its bounded closure,
so all probability statements involve closed sets.

This is a lower packing-dimension/null-set assertion for the original
terminal spatial law, stronger than a single unconditional Shannon
slope. It still permits singular measures on sets of full packing
dimension. It does not establish Lebesgue absolute continuity, common
unblurred overlap, or the classical Holder target.

## 2. A deterministic entropy/mass lemma

Let mu be any probability on R^d with one finite positive moment, and
suppose for all sufficiently small r>0,

    H(floor(W/r))>=delta d log(1/r)-C,       W~mu.          (FCD3)

Let E be bounded with upper box dimension m<d, and p=mu(E). Choose
any m'>m. The number of mesh-r cubes intersecting E is at most
C_(E,m') r^(-m') for all sufficiently small r. Thus

    H(floor(W/r) | W in E)<=m'log(1/r)+C_(E,m').           (FCD4)

Every probability with a finite positive moment has the general upper
lattice entropy bound

    H(floor(W/r))<=d log(1/r)+C_mu,       0<r<=1.          (FCD5)

For completeness compare the lattice probabilities with normalized
weights (1+|rj|)^(-d-gamma), gamma>0. Their normalizing sum is at most
C r^(-d), and the logarithmic cross-entropy is bounded by the assumed
positive moment. The entropy inequality follows from nonnegativity
of discrete relative entropy.

If 0<p<1, the conditional law on E^c also has a finite positive moment.
The entropy chain rule with the binary event {W in E} gives

    H(floor(W/r))
      <=H_bin(p)+p H(floor(W/r)|E)
                    +(1-p)H(floor(W/r)|E^c)
      <=[p m'+(1-p)d]log(1/r)+C_(mu,E,p,m').              (FCD6)

The endpoint cases p=0,1 follow directly from the corresponding
one-population estimate. Combining FCD3 and FCD6 and sending r to zero
proves

    p(d-m')<=(1-delta)d.                                 (FCD7)

Hence whenever m'<delta d,

    p<=c_m':=(1-delta)d/(d-m')<1.                        (FCD8)

Only the coefficient in FCD3 matters; its additive constant may be
arbitrarily large but finite. For delta=1 the right side is zero
directly.

## 3. Apply the lemma to every actual conditional future

Fix a deterministic s<T and retain the complete past F_s. Under almost
every regular conditional future law, the ORIGINAL kinetic process
still has its same predictable compensated jumps, the same bounds and
evenness, and initial phase equal to the observed (X_s,V_s).
This is ordinary conditioning on a past sigma field, not conditioning
on a future clock, terminal event, or success path.

The conditional stable maximal estimate gives finite positive moments
of future increments. A Galilean translation by the observed phase
reduces the conditional initial moment to zero. The spatial terminal
law under that conditional future therefore satisfies FCS4 with the
SAME coefficient delta d, though its additive constant can depend
on s,T and the observed phase. Translations of E preserve its box
dimension and its small-scale cube count exponent.

Choose once m' with

    upper_dim_B(E)<m'<delta d.

Apply FCD8 under each conditional future law. It gives

    M_s:=P(X_T in closure(E)|F_s)<=c_m'<1                 (FCD9)

almost surely. The bound c_m' is independent of s, the observed past,
the conditional initial phase, and the additive entropy constant.
The preceding moment payment is sufficient even when the actual
initial law is not supported on one common compact.

To avoid simultaneous versions over uncountably many times, apply
FCD9 only on one fixed deterministic sequence s_n increasing to T.
The intersection of their full-probability events is still full.

## 4. Chronology turns the strict conditional deficit into zero mass

The position process is continuous. Hence X_T is measurable with
respect to F_(T-):=sigma(union_(s<T)F_s), and in particular with
respect to sigma(union_n F_(s_n)) after adjoining the usual null sets:
X_(s_n)->X_T.

The upward martingale convergence theorem therefore gives

    M_(s_n)->1_(X_T in closure(E))       almost surely.   (FCD10)

Every term is at most the same c_m'<1 by FCD9. On the terminal event
the limit would equal one, a contradiction. Therefore that event has
probability zero, proving FCD1. Countable subadditivity proves the
countable-cover version and FCD2.

This is the extra physical-chronology step. A single unconditional
bound FCD3 would only give FCD7 and could allow positive mass on E.
The uniform leading coefficient under every actual conditional future
is what makes the terminal indicator impossible.

## 5. Exact relation to the existing concentration results

The dependency FCS26 v1 is
notes/fourier_characteristic_entropy_bounds_and_focal_spatial_information.md,
blob 820d0e36331f650f21af7e331c415e7608c0bf29. FCD uses its direct focal
spatial coefficient delta=lambda/Lambda, not the projected consequence
of the phase FHB coefficient.

CPC, research/2026-11-01-window/lower_activity_clock_conditional_power_concentration.md
(02a568f49db741bb2f562391accbba6432551f05), already proves antiatoms and
a positive scalar-projection power small-ball exponent, even with its
specified retained finite outer clock and only a small-mark lower
floor. Those conclusions are not new here and are stronger in their
small-ball/conditioning scope. FCD instead yields an explicit
d-dimensional packing threshold delta d for the full-floor original
law. No universal numerical comparison with CPC's separately
constructed exponent is asserted.

STC, research/2026-11-01-window/lower_activity_stable_singular_terminal_construction.md
(2f8cbf2760559d6748103b552b29e356fe60413d), shows why even this
chronological dimension upgrade cannot be called an endpoint density
theorem. Its actual stable-comparable singular terminal law is not
excluded by FCD's null class.

The remaining mixing gate concerns common measures for two genuine
native populations, with their common kinetic field and source record.
Two mutually singular measures can both have packing dimension d.
Neither FCS nor this conditional upgrade supplies that common measure.
