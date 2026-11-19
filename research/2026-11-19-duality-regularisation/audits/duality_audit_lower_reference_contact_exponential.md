# Independent audit of the lower-reference contact exponential source

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Candidate: `notes/mollification_lower_reference_exponential_contact_source.md`,
blob `2a172912cb70fa9ffb7fe7673eddb36bd0008b90`.

Verdict: **NO_GAP_FOUND in E1--E10 and the stated constant-reference
passage.** The actual Doob law and a successful source/communication
parameter comparison are separate steps, as the candidate states.

I read the complete candidate and reconstructed its original contact
support, scalar paired inequality, exact reserve factors, full radial
integration, cap convention and weak passage. The full lower-tail/
constant-row source note `7c7daba997c1f990183ee446e49e7ab7639f378b`
was read in the earlier current-window audit. The current argument
uses its elementary contact support directly, as verified below.

## 1. Original contact support and the correct second difference

At a fixed output, compare the selected contact with its original
velocity translates v*+w and v*-w at the unchanged original x*.
Their forecast contact translates are J_c w and -J_c w. Adding the
two minimizing-contact inequalities cancels the linear penalty
increment and leaves

    d(w)+2 w^T J_c^T H J_c w>=0.

Global nonnegativity of the ORIGINAL g separately gives d>=-2g.
Thus `d_-<=2 min(K|w|^2,g(contact))`, exactly E4. This controls the
negative curvature of the original selected contact field, not the
possibly cusped output envelope W.

The cap only decreases each output receiving value. Consequently
G_w is nonnegative and `G_w+G_-w=d-a` is exact, including capped
receivers. At a strict nonplateau sender, W=g(contact)+P_pre,
so the exponential pair satisfies the arithmetic-geometric lower
bound exp(n-m) with m=kappa d/2 and n=kappa G/2. The factor one
half in the original generator is already present in these two
definitions.

## 2. Scalar inequality and retained reserves

For m>=0,

    k m+ell(exp(n-m)-1)
       >=ell n+(k-ell)m>=ell(n+m),

because k>=lambda=2ell. For m=-b<0, after subtracting ell(n+b),
the remainder is at least

    ell(exp(b)-1)-(k+ell)b.

Its tangent lower bound is -k b. Its minimum is attained at
`b=log((k+ell)/ell)` and equals
`-[(k+ell)log((k+ell)/ell)-k]`. The bracket is increasing in k,
so replacing k by Lambda gives the candidate's C_*. These two
lower bounds prove E6 for every m and n>=0.

Integrating E6 gives coefficient `kappa lambda/4` on |d|+G.
Since |a|<=|d|+G,

    (kappa lambda/8)(|a|+|d|+G)
                          <=(kappa lambda/4)(|d|+G).

Therefore E8 is a legitimate smaller reserve. In particular the
full original receiving gap is still paid. It is not replaced by
an independently selected center or by only its output curvature.

## 3. Exact height-sensitive radial error

The adverse scalar term is bounded by

    min(Lambda kappa K |w|^2,Lambda kappa g(contact),C_*).

Writing r=sigma/2, the complete radial integral equals the stated
constant times A^r B^(1-r), with
`A=Lambda kappa K` and `B=min(Lambda kappa g(contact),C_*)`.
This proves E9 with a structural constant and the retained factor
`min(kappa g(contact),1)^(1-r)`. Every outer mark is included.

At g(contact)=0, global nonnegativity gives d>=0 at every mark, so
the error really vanishes. There is no division by g or a source
floor. The weaker bound g(contact)<=U is available off the plateau
but is not used in E9--E10.

At a plateau sender, h is at its global minimum. Its time derivative
vanishes almost everywhere there and L_ell h>=0. Setting the contact
reserve and contact error to zero on that set therefore preserves
the global inequality. No plateau source is inferred by applying
an active-contact identity where it is not valid.

## 4. Distributional and reference-law passage

The fixed full quadratic metric supplies phase semiconcavity, and
the cap and strict guard keep the relevant preterminal regularity
global at the fixed classical stage. The decreasing convex scalar
composition makes h semiconvex with a finite lower Hessian bound.
Its local BV-gradient second-difference estimate and bounded outer
tails make its full fractional generator locally L1 for sigma<2.

Thus the a.e. source inequality has the displayed distributional
meaning. Fixed forecast phase convolution commutes with the constant
ell row and its deterministic J_c direction. It does not introduce
another nonlinear selector. The adverse potential in E10 is bounded
on the finite fixed-metric interval and converges almost everywhere
under the spatial approximate identity. Constant-reference occupation
absolute continuity and domination justify its passage. The positive
reserve passes by Fatou, with bounded continuous endpoints.

One may first work away from the entrance and on a compact spatial
stop; the explicit stable reference has bounded densities there.
The bounded adverse potential and endpoint continuity then remove
the entrance buffer, while nonnegative Fatou retains the reserve.
The literal stopped receiver is the value of the declared capped
observable. This is the same constant-reference interface used in
the audited upper-reference exponential note.

## 5. Scope

The source refers to a specified measurable true contact selection
at almost every active phase point; any later law must preserve
that carrier or justify its passage. The full original d, output a,
and receiving G remain distinct in E8. A later Doob transform will
in general be asymmetric and have an additional velocity drift;
none is asserted or discarded in this analytic note.

This audit certifies the new contact-sensitive source and its
constant lower-reference passage. Replacing g(contact) by a global
height or using an unconditional surrogate law would be a separate
loss or a separate obligation. No target theorem or parameter
closure follows from this audit.
