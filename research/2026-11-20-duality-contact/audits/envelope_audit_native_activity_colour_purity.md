# Independent audit of ACP35 state-activity native colour purity

20 November 2026. Auditor: /root/envelope.
**NO_GAP_FOUND within the stated actual-feature and normalized-control scope.**

Candidate:
\`../notes/original_native_activity_colour_purity.md\`,
exact blob \`4df56cda2d3f6d8ecdae8db7b55ffbb7f5d9fd74\`.
The file was read in full. HCL35 was written by this auditor; HSP35 v2
and DHR35 have already been independently audited in the scopes cited
in their respective audit files. HSP S4, including its exact normalized
generator, joint mark topology, and exclusion of a finite-height jump
to r=1, was reread specifically for the receiving-side check below.

## Reconstruction

For c=F/(1+F), S=A-Pc, and the nonnegative colour error d, the product
identity with the FULL original row is

    P(dc)=A d-d S+c Pd+Gamma(d,c).

There is no factor one half in Gamma under the displayed convention.
The actual dynamic product target, its entrance value y_0, and
terminal near-positivity give

    E integral d S
       <= A E integral d+E integral |Pd|
           + E integral |Gamma(d,c)| + y_0+epsilon.

The latter mixed term is at most
\`sqrt[(E integral Gamma(d))(E integral Gamma(c))]\`.
The concave-height source identity gives Gamma(c)<=S, so A7 and A9
follow exactly. All quantities are on the same source/time/mark
carrier. Ordinary colour convergence alone would not give A9.

Since Pi_n is weighted by 1+S_n, A9 implies that its limiting source
label is i even on q=0 activity. HAT's separately established physical
and source-height tightness is needed here and is correctly retained.
On any finite height compact, the harmonic-union plateau comparison
and the same EHT joint lower trace give A12. No random-activity
path-locality is used.

## Receiving annuli and small joint marks

The factor (1+S_n) in Pi_n cancels q_n in its normalized jump kernel.
Thus A13 is the literal full original labelled-jump square on Pi_n J_n.

On a compact annulus bounded away from the origin in
\`(w,zeta)\`, the normalized jump rates are uniformly bounded:
physical w away from zero is paid by the stable rate, while a height
increment away from zero is paid by the normalized joint second moment.
Consequently source colour purity passes after multiplying by that
annular kernel. Together with A13 it gives the same receiving colour.
This remains valid for an annulus containing w=0 and zeta!=0; such
vertical jumps are not silently dropped.

On compact receiving-height ranges the genuine receiver phases and
heights stay in the region of the joint native lower-trace argument.
Finite-height HNU purity then identifies the own-height epigraph at the
receiver. Exhausting those ranges is legitimate. In particular,
HSP S7 explicitly excludes a jump from a finite source r<1 to r'=1:
the convex f_R constraints cannot accommodate its linearly growing
R contribution. Thus there is no omitted infinite-height endpoint
behind the stated finite-height vertical-jump conclusion.

The total nonnegative label square tends to zero, so its possible
small-joint-mark diffusion mass is also zero. This says nothing against
a vertical HEIGHT diffusion or height jump with unchanged colour.

## Countable mixtures and limits

For each DHR finite-height entrance band the assumptions hold with
its actual feature errors and source certificates. The c target
budget is bounded by 1+AT per unit probability after passage to its
component limit. Hence the total state-activity of omitted bands is
controlled by their probability mass times T+1+AT, rather than by
their possibly infinite first original-height moment. The fixed-band
then countable-mixture order is sound.

The result is native fidelity on the full state-activity source and
its retained joint receiving marks. It does not turn that activity
into ordinary physical occupation, attach it to the instantaneous
represented particle, price a fixed crossing-time receiver, or give
spatial overlap. Those distinctions remain explicit in ACP.
