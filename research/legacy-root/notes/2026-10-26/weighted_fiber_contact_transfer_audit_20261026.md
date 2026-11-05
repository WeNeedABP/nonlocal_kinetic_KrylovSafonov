# Independent audit: actual-law weighted fiber contacts

Date: 2026-10-26. Reviewer: /root/independent_route.
CANDIDATE_VERSION: weighted_fiber_contact_transfer_20261026.md,
Git blob 825b00d03e0e5a21eab3ac2b8b347636ea1ecd8d.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate worker review of the full written WFC1--4 source. The reviewer
did not author the double-good-annulus argument. The reviewer authored
the RLM/RTC likelihood inputs used in conditional WFC4; this dependency
overlap is disclosed. This is ordinary mathematical scrutiny, not
formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked WFC1--3 and the conditional quantitative inference in WFC4.
Reconstructed the annulus scaling, mirror-pair selection, interpolation
exponents, measurable-record integration, and fixed interior contacts.
The source's negative contact transport budget B remains unproved.
No uniform velocity-fiber flatness or full target Holder result is checked.

VERDICT: NO_GAP_FOUND.

## Most fragile step: the double-good annulus

Let D=f(v_*)-g_*>0 and suppose D exceeds the structural multiple of
epsilon needed to make r=(A_d epsilon/D)^(1/d)<r0/4.
In A_r={r<|w|<2r}, the positive and negative receiving bad sets each
have volume at most 2epsilon/D, because both receiving balls lie in
B_r0(v_*). Thus their union occupies at most 4epsilon/D.
Choosing A_d large gives a double-good subset of fixed positive
relative annulus volume. Both values are then at most g_*+D/2,
so their centered second difference relative to f(v_*) is at most -D.

On the whole small ball the contact condition gives
delta_w^2 f<=C_P a|w|^2. Combining the two pointwise bounds can be done as

    delta_w^2 f<=C_P a|w|^2-D 1_double_good.

Therefore the centered integral is at most

    C a int_0^r0 rho^(1-sigma)drho-c D r^(-sigma).

The first term is finite for every sigma in (0,2). The second is
c D^(1+sigma/d)epsilon^(-sigma/d).
This argument does not need D to dominate a, and consequently there
is no standalone a term in the resulting bound on D. This is the
material improvement over a one-sided favorable-receiver estimate.

Solving D^((d+sigma)/d)<=C epsilon^(sigma/d) B gives exactly
D<=C epsilon^[sigma/(d+sigma)] B^[d/(d+sigma)].
The small-D case contributes Cepsilon, as stated.

## Actual-measure integration

On the fixed admitted source/receiving range, K(V,u)>=k_*>0 for
almost every u. Hence

    int_Brec g(u)du
      <=|Brec|g(V)+|Brec|^(1/2)k_*^(-1/2) Gamma_K(g)(V)^(1/2).

Integrating against a measure of mass at most one yields
int epsilon_f<=C(A+sqrt E).
Applying Holder to the WFC1 product gives the exponents theta and
1-theta and only the integrated negative transport budget B.
There is no evaluation of Gamma at the new contact velocity.

## Contact interiority and conditional rate application

For the quadratic penalty 4|v-c|^2/r_v^2 and 0<=g<=1,
comparison with v=c implies |v_*-c|<=r_v/2.
Every open ball of radius r_v/2 about such a maximizer lies in the
maximization ball, so the contact comparison required by WFC1 holds.
Also g(c)<=g(v_*). The stated measurable selection convention is enough;
no differentiation of the selection or its center is used.

For WFC4, the actual bounded observation weight leaves A and E at
exp[-L/2+o(L)] up to structural constants and polynomial count factors.
Thus Z<=exp[-L/4+o(L)]. A budget B_l=exp[o(L)] makes
Z_l^theta B_l^(1-theta) tend to zero. The inference is conditional on
that budget and does not replace it by original martingale drift
at V. The text explicitly retains the discrepancy
(v_*-V) dot D_x g, which is the decisive unresolved term.

## Source/essential-norm qualification

The pointwise use of H=||h||_infinity is via the coefficient-free
continuous truncated extremal inequalities from FCU2, not a choice
of the pointwise representative h(t,x,v_*). The receiving values are
in the classical continuous interior; exterior values enter only
through their essential L-infinity tail bound. These conventions
are stated in the candidate and are necessary for its pointwise contacts.

No issue requiring repair was found within the stated scope.

## Addendum: explicit hard-cutoff energy variant

ADDITIONAL_CANDIDATE_VERSION: revised source blob
`a48df62bf043579edfb8043de894567da2eec2a3`, inspected after the original
verdict. The original frozen review above is retained unchanged. The
author added WFC2.3 and the corresponding WFC4 premise/limit-order text.

ADDITIONAL_VERDICT: **NO_GAP_FOUND** in these additions. If the actual
energy kernel vanishes on |u-V|<=eta, split the receiving fiber integral
into that ball and its complement. The first part is at most C eta^d
since 0<=g<=1. The complement retains the fixed source/receiving lower
bound, so the original Cauchy-Schwarz estimate applies to the ACTUAL
cutoff energy. Thus Z=A+sqrt(E)+eta^d is correct, with structural
constants absorbed in the inequality. The pointwise contact estimate
continues to use the original full PDE; no cutoff is silently inserted
in WFC1. A full stable baseline instead gives the original formula.

The revised WFC4 explicitly assumes the verified actual aggregate/count
or sequential ratio bounds before invoking RTC/RLM. Entropy is not
substituted for a second-moment estimate. For fixed l, the microscopic
cutoff can be chosen afterward so that eta^d is negligible compared with
the displayed exponential Z bound, simultaneously with the separate
classical-test consistency requirement. No uniform derivative bound is
asserted or required to make that individual choice. The negative
contact transport budget remains the same explicit unproved condition.

## Addendum: the audited solution-specific crossing transfer rate

ADDITIONAL_CANDIDATE_VERSION: `weighted_fiber_contact_transfer_20261026.md`
Git blob `08c87a9b9cd065082b7bc680fc37f88b471656be`, specifically the new
WFC4.2--3 rate paragraph. The preceding frozen-version reviews remain
unchanged. I authored SCT, whose final source has now received a separate
complete audit; this application review is not another independent audit
of SCT itself.

ADDITIONAL_VERDICT: **NO_GAP_FOUND** in the quantitative inference.
SCT's actual FWP gap and energy bounds A,E<=exp[-L+o(L)] imply
Z=A+sqrt(E)<=exp[-L/2+o(L)]. With theta=sigma/(d+sigma), the nonlinear
WFC2 factor for B<=exp[bL+o(L)] with 0<=b is at most

    exp[(-theta/2+(1-theta)b)L+o(L)].

Its exponent is negative precisely for b<theta/[2(1-theta)]=sigma/(2d).
The constant 1+H+a in that factor is harmless. The prior intermediate
source blob b3cc3db0f7460f515f008e3aff967c0e19c2931d omitted 0<=b;
the author added it after review so that the stated decay rate also
handles the constant term correctly. The vanishing conclusion itself
would remain true for negative b, with b replaced by zero in that rate. The
hard-cutoff variant still requires choosing its eta^d error after fixing
l, or one may use the full stable baseline. The paragraph correctly
states only a sufficient conditional contact budget; it does not prove
that budget, identify the transport derivatives at two velocities, or
alter the actual observation record.

