# BPE36 — A fixed velocity cutoff does not evade the periodic encoding test

21 November 2026 UTC. Author: `/root/direct_proof`.
**Short classical extension of audited PBE36; independent audit requested.**

Use the target equation in d=1 and a fixed period 0<P<=1/64. The
full source row is P-periodic whenever the two senders are legal, as
in PBE36. Replace global periodicity of f by only

    f(t,x,v+P)=f(t,x,v)
                     whenever v,v+P belong to (-3/4,3/4).      (B1)

Outside that buffer f is only bounded, with its original full receiving
values retained. Then the exact target Holder estimate still holds
with structural constants independent of P.

Choose an integer m with `a=mP in [1/16,5/64]`. For |v|<5/8, the
two senders v and v+a and all intermediate periodic shifts lie in the
buffer. Hence f_t, f_x and the two sending values agree under a.
The collision difference is exactly

    L_k f(v+a)-L_k f(v)
       =PV integral [f(v+a+w)-f(v+w)] k(t,x,v,w)
                                             |w|^(-1-sigma)dw. (B2)

For |w|<=1/64, both receivers and their intermediate periodic shifts
stay in (-3/4,3/4), so this integrand is zero. On every other mark its
absolute value is at most 2||f||_infinity. Therefore the FULL difference
has the uniform bound

    |L_k f(v+a)-L_k f(v)|<=C_sigma Lambda ||f||_infinity. (B3)

No cutoff is inserted into the original operator; B3 pays precisely
the uncancelled original tail. Subtracting the two actual equations gives

    a f_x=L_k f(v+a)-L_k f(v)+h(v+a)-h(v),
    |f_x|<=C[||f||_infinity+||h||_infinity]
                                  for |v|<5/8.                (B4)

At each fixed x, the nonkinetic parabolic equation consequently has
bounded source `h-v f_x` on that velocity ball. The ordinary extremal
Holder theorem and fixed-buffer cutoff argument already checked in
PBE36 give uniform Holder regularity in (t,v) on the target interior.
Combining it with B4 proves the full Euclidean target estimate for
this buffered-periodic subclass.

In particular a proposed CSI invariant-profile encoding multiplied by
a fixed velocity cutoff equal to one on (-3/4,3/4) remains in this
class. Its nonperiodic exterior cannot be used as an unpriced escape:
it contributes only the bounded tail B3. A genuinely varying envelope
INSIDE the target buffer, or a nonperiodic correlated multiphase
construction, is a different case and is not excluded by this note.

Exact input: PBE36,
`direct_periodic_invariant_phase_backward_encoding_test.md`,
`987cbc24d569c4fff6a5e119545a13e60a58cd21`; independent root audit
`79aefd1331467f80e263d6eedf92b8411a8f92a1`, including the primary
Chang Lara--Davila Theorem 5.1 check. The new argument here is B2--B4,
not a new attribution of kinetic regularity to that external theorem.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
