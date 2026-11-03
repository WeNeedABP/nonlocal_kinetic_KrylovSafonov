# Audit of the finite-source own-chart completion

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Reviewed source: `entropy_finite_source_cemetery_chart.md`, blob
`e05bec448a782fb86581c9003fc9c993991c57ca`.

Verdict: **NO_GAP_FOUND** in FSC1--7 under the exact hypotheses stated
there. I read the entire note and independently reconstructed the source
completion, convex correction, positive moving-line estimate, synchronized
normal lift, and the conditional FPE application. I also reread FPE and
TEC in full. The application retains FPE's original bounded-jump/H6
scope; the current is lifted into its newly constructed weighted chart.

## 1. Source signs, traces, and conserved completion

The positive birth source q^+ is supplied by a line before its source
time and disappears at that time. The negative source q^- is continued
by a line after its removal time. Testing a complete affine line with
velocity M and retaining its time endpoint gives, respectively, the
sources -q^+ and +q^-. Thus the combined cemetery measure satisfies

    partial_t C+M partial_x C=-q.

The total mass is exactly `m_0+q^+((0,T)xR)`. The completed momentum
source is `b-Mq`, with the displayed sign. At any time atom the added
spatial measure has jump -q at the SAME spatial point, so the mass
source cancels before a hinge potential is differentiated. This is an
explicit deterministic completion of measures, with no backward
physical process or unstated trajectory superposition.

The finite source and bounded velocity provide the weak one-sided
spatial traces used in these balances. Compact spatial support allows
the usual bounded CDF tests after a harmless compact cutoff. Endpoint
conventions are consistent with the stated right version at source
atoms and with the separately retained physical current faces.

## 2. Correct convex Hessian and time-atom payment

For the completed hinge H, conservation and momentum give

    H_xx=rho^tot,       H_tx=-j^tot,
    H_tt=P^tot-b^tot((-∞,x]).

The last cumulative term is a signed time measure with a bounded
spatial factor, dominated by the time projection of `|b|+M|q|`.
Adding the time-only potential with second derivative beta therefore
produces the positive moment matrix plus a nonnegative time-diagonal
measure E, with `0<=E<=2 beta(dt)dx`. This reconstructs the sign and
positivity of FSC7. No convexity of the uncompleted weighted hinge
is assumed.

The completed mass is uniformly bounded and its velocities are bounded.
Consequently H and the correcting potential have bounded gradients on
finite windows. After time smoothing, E is bounded by twice the
smoothed beta independently of x. Its product with the observed first
current component integrates in x to at most the uniform active mass.
This proves FSC12 even for atoms or singular continuous parts of beta;
there is no unproved posterior evaluation at those times.

## 3. Both moment interactions are paid

For the active-active interaction, the SAME weighted positive phase
measure is in both Hessian and current factors. Direct expansion gives
the two terms in FSC8, including its quadratic first component. The
threshold interval supplies one velocity gap in the straddling term,
and bounded active velocities pay the remaining factor. Thus FSC4 is
exactly sufficient for FSC9. This does not cancel an asymmetric tag
term in the old unweighted chart.

For an arbitrary complete cemetery line ell(t), differentiation of
`integral G(x-ell(t))rho_t(dx)` gives the flux `j-Mrho` plus the source
pairing with q. Rearranging gives FSC10 with signs

    nonnegative flux = initial - terminal + source.

Its upper bound is `m_0+|q|`; the terminal term is nonpositive and
`0<=G<=1`. The flux is nonnegative because M>R. Completing each
one-sided cemetery line to a full line can therefore only increase
the interaction. Tonelli over |q| gives FSC11, with no probabilistic
conditioning and no need to disintegrate the active current into arcs.

The cemetery moment matrix times the active threshold vector is
exactly

    C_e integral 1_(v<a)(v-M)(-M,1) nu_e(dv).

Its magnitude is bounded by a constant times the same positive flux
`C_e(Mrho_e-j_e)`. There is no cemetery-cemetery term, since the
physical current being pushed remains the given active current.

## 4. Time smoothing and current passage

For each fixed spatial smoothing, the bounded mass and bounded velocity
make all relevant moment and horizontal fields bounded and locally L1.
Their time mollifications converge in L1 and their products converge
in L1. Choosing the time scale only after the spatial scale therefore
recovers the SAME-time pressure estimate. The correction term is already
uniform in both scales by the separate time-atom argument.

The smoothed corrected potential is convex, so its map Id+gradient is
injective with a 1-Lipschitz inverse. Pushing the ENTIRE observed current
and boundary preserves the paid vertical and zero-current boundary
mass bounds. The horizontal estimates just checked supply the remaining
mass. Uniformly bounded gradients keep localized images in one compact
region, giving a normal subsequential limit. The convex-resolvent and
straight-homotopy pushback argument is the same valid one as CBL7.

## 5. The FPE application has the stated finite sources

I read `current_full_phase_reverse_entropy_balance.md` in full. Its
actual equation includes the original row and a finite signed phase
remainder Q_h with genuine postphase values. Testing it with the bounded
smooth functions chi_R and v chi_R gives exactly the two sources in
FSC13, including every spacetime-cutoff term. The velocity cutoff acts
on the weighted law; its full original-row generators act at all
departure velocities. Their boundedness follows from the stable upper
row, so no unbounded source-atom velocity test is inserted.

Testing with chi_R eta_a and differentiating in a gives the horizontal
threshold current, vertical component `-L_K(chi_R eta_a)`, and the
specified cumulative Q_h/cutoff boundary. The sign of the third current
component is correct. For the integrated second difference, the
distributional second derivative has the hinge delta term plus bounded
smooth cutoff terms. Integrating the delta term over a is at most one;
the triangular second-difference kernel then gives C|w|^2 at small
marks. Bounded compactly supported tests give a constant at large marks.
This proves FSC14 at every stable order.

The fixed-h temporal supremum moments and the inherited positive tube
moment strictly above one pay the pair weight BB' by Holder. This is
conditional on FPE's actual bounded-jump/H6 hypotheses and uses both
weights from the same old partner law. It does not extend that law or
its moments to an unsupported full-tail scope.

## 6. Remaining scope is real

The theorem supplies a normal lift in the chart built from the weighted
population and its finite physical sources. TEC's entropy potentials,
ordinary/collapsed identities, and source-cohort curve theorem have not
been transferred to that chart. The old unweighted chart's EMD mass
debt is not disproved by obtaining a different chart. A comparison of
positive Hessians alone does not give the needed Euclidean transition
bound. Arbitrary history restrictions still need their own boundary
and positive-subcurrent arguments. These qualifications in FSC8 are
essential and remain part of this audit's verdict.
