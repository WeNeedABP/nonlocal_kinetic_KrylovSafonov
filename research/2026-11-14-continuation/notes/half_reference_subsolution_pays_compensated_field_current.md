# A half-reference subsolution pays the compensated native field current

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **RHP**, version 1.
Status: proved strengthening of RBE; exact-file audit requested.

The square-root energy in RBE has a POINTWISE payment by the favorable
complete reference-kernel potential. Young's inequality therefore pays
the fixed-output bridge drift against a centered native-field test, or
against the balanced opposite-color pair test, by a fraction of that
potential and the original native quadratic work. After the existing
horizon averaging the latter error is linear in d_j and uniform in the
fine floor. The terminal k reaction is still displayed and unresolved.

## RHP1. Exact definitions and the half-kernel bound

Keep RBE v1, exact blob `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6`,
including its SAME original population, full q, native g, fixed output
F, latent Gaussian Z, and

    tau=T-t,   a=A tau,   z=log(tau_*/tau),
    W=(F-X-epsilon Z)/tau,   y=W-V,
    psi_a(y)=sqrt(K_a(y)).

Let A^g denote the full natural velocity generator with its canonical
drift, and c_g=L_q g/g, which is bounded structurally. Define

    ell_0=(sigma+1)/tau * p_a(y)/K_a(y)
                +L_q^v[g(v)K_a(W-v)]/[g(v)K_a(y)].       (RHP1)

This is exactly RBE17's unnormalized, fixed-output space-time potential.
The following direct estimate holds for EVERY frozen original even row:

    A^g psi_a(y)/psi_a(y)
                >=-C_0-(C_1/a)p_a(y)/K_a(y).             (RHP2)

Here the physical v action keeps W fixed. To prove RHP2, put
R=a^(1/sigma)+|y|. For R below one fixed small number, split physical
marks at cR. The RKP relative first and second kernel estimates imply

    |D_w^2[g(v+w)psi_a(y-w)]|
                           <=C g(v)psi_a(y)R^(-2)

on the inner segment. The original-even paired small action is bounded
below by -C g(v)psi_a(y)R^(-sigma). In the entire complementary region,
discard the nonnegative incoming term and bound the full outgoing term
by the same quantity. For R bounded below, use a fixed inner radius
and bounded relative derivatives; the resulting lower bound is
-C g(v)psi_a(y). Every actual mark remains in the underlying generator.

Finally RKP1--2 give

    p_a(y)/(a K_a(y))>=c R^(-sigma).

Subtracting c_g from L_q(g psi)/(g psi) proves RHP2. The argument
uses no logarithmic incoming improvement and no derivative of q.
The natural canonical drift is included through the exact ground
identity, rather than bounded as a separate first-order term.

## RHP2. Pointwise domination of the square-root jump energy

Consider the half space-time reference

    H_half(t,x,v;F,Z)=tau^(-d/2)psi_(A tau)(W-v).         (RHP3)

Under D_g=partial_t+v.grad_x+A^g, direct differentiation gives

    ell_half:=D_g H_half/H_half
       =(sigma+1)/(2tau) * p_a/K_a +A^g psi_a/psi_a.

Choose A ONCE, structurally, large enough that
(sigma+1)/2-C_1/A>=0. Then

    ell_half>=-C_0.                                     (RHP4)

Enlarging A in this way preserves the existing IRA source and fine
construction: the choice is fixed before every prefix and native limit.

The exact jump product rule applied to H_half^2=tau^(-d)K_a gives

    ell_0-c_g=2ell_half+Gamma_g psi_a/K_a,

    Gamma_g psi_a
       =int Q^g(w)[psi_a(y-w)-psi_a(y)]^2nu(dw).         (RHP5)

Consequently there is one structural C_* such that

    0<=Gamma_g psi_a/K_a<=V_ref:=ell_0+C_*.              (RHP6)

In particular V_ref is nonnegative pointwise. This is stronger than
integrating the square-root energy against the entire parent mass.
The physical row, large receivers, and lower reference face are all
part of V_ref. It is not just the lower face alone.

## RHP3. A centered test pays only a fraction of V_ref

Let B be the SAME native field. Write

    C_K B=(A^(gK)-A^g)B
        =int Q^g(w)[K_a(y-w)/K_a(y)-1]Delta_w B nu(dw).

For ANY measurable r and chi with |chi|<=|r|<=1, the exact factorization
of RBE, followed by Young's inequality and RHP6, gives

    |E_N[chi C_K B]|
       <=eta E_N[r^2 V_ref]
                     +C_eta int g(V)Gamma_g B dM_t,     (RHP7)

for each eta>0. Indeed the first Young factor is
chi^2[psi_a(y-w)-psi_a(y)]^2. After multiplication by the original
IRA weight it is at most E_N[r^2 Gamma_g psi_a/K_a]. The second
factor is
[psi_a(y-w)+psi_a(y)]^2(Delta_w B)^2; BOTH its sending and receiving
reference integrals are bounded by Cz, exactly as in RBE8. Thus
the remainder is the original full Gamma_g B, with no reference
row or new field substituted.

This applies in particular to r=I-u(F), but also to the centered
native value r=B-E_N[B|F]. It does not require a derivative or
regularity estimate for the posterior.

## RHP4. Critical horizon averaging is uniform in the fine floor

Let G(t)=int g(V)Gamma_g B dM_t and suppose int G(t)dt<=C d_j.
For the fixed horizon interval J=[T_-,T_+] and every nonnegative
weight omega depending only on tau, Tonelli gives

    int_(tau_f)^H omega(tau) int_J G(T-tau)dT d tau
                       <=C d_j int_0^H omega(tau)d tau. (RHP8)

The actual admissible domain may be retained; extending its positive
integral to this rectangle only enlarges the upper bound. The same
argument applies to the native absolute Bellman drift work.

For the critical factor omega(tau)=z(tau)exp(-C tau), the right-side
integral in RHP8 is finite independently of tau_f. Thus RHP7 gives

    |int omega E_N[chi C_K B]d tau dT|
       <=eta int omega E_N[r^2 V_ref]d tau dT+C_eta d_j. (RHP9)

There is no hidden factor M or 1/tau_f in this native remainder.
The favorable potential is retained on the right and must actually
be available in any application; RHP9 is not an absolute O(d_j)
bound after deleting it.

As a separate useful sharpening of RBE's audited sufficient estimate,
apply RHP8 directly to RBE12 with the same omega. Its field-work
factor is at most C d_j, and its square-root-energy factor is at
most C[1+z(tau_f)]. Therefore the absolute critical-prefix error
can be bounded by

    C sqrt(d_j[1+z(tau_f)]),                            (RHP10)

instead of RBE14's larger sufficient bound C z(tau_f)sqrt(d_j).
This sharpening preserves RBE's exact-file audit pin. RHP9 is a
different, signed absorption estimate and retains V_ref explicitly.

## RHP5. The compensated opposite-color field current

Use BCP/RBE's exact pair

    Pi=n_0(dz_0,F)n_1(dz_1,F)/p(F),
    D=B(t,X_1,V_1)-B(t,X_0,V_0),       |D|<=1.

Its marginals are N_i r_i, r_0=u and r_1=1-u. Under the independent
two-copy fixed-output generator from RBE24,

    D_pair(D^2)
      =2D[D_(gK)B_1-D_(gK)B_0]
                        +Gamma_(gK)B_0+Gamma_(gK)B_1.  (RHP11)

Here D_(gK) includes physical time and transport; each B is the
same field evaluated in the indicated copy. When one copy is
integrated out, a drift term on copy i has test
r_i E_other[D|copy_i,F], whose magnitude is at most r_i. Thus
RHP9 applies with r=I-u to each term. The native D_g B term is
zero for U before its fixed future reward, or is paid by the
already established Bellman curvature work. RBE15 pays the full
Gamma_(gK) terms, and RHP8 makes their critical-weight integral
at most C d_j. After harmless rescaling of eta,

    |int omega int D_pair(D^2)dPi d tau dT|
       <=eta int omega E_N[(I-u)^2 V_ref]d tau dT
                                                    +C_eta d_j. (RHP12)

This is a complete compensated native field-current estimate at
the exact pair observation. The common field's receiving work is
not replaced by an instantaneous source trace. Every residual
physical mark is included through the full bridge commutator.

The pair field energy E=int D^2dPi also satisfies

    0<=E<=R,
    R-E<=2 sum_i int |B-I|dN_i.                         (RHP13)

The first inequality uses |D|<=1. The second follows from
1-D^2<=2[(1-B_1)+B_0] and the marginal bounds N_i r_i<=N_i.
Thus its energy is a legitimate candidate controlled by the existing
fine risk budget. This does not by itself give a positive source
floor for E or identify its terminal faces; those must be checked
in its complete RBE24 ledger.

## RHP6. Equivalent conditional-variance field ledger

There is an exact formulation without the opposite-color denominator
correction in the potential. Put

    b(F)=E_N[B|F],
    V_B=int (B-b(F))^2dN.

Using RBE23 and the ordinary chain rule for the two output moments
E_N B and E_N B^2 gives the complete FORWARD identity

    partial_t V_B
       =E_N[2(B-b)D_(gK)B+Gamma_(gK)B]
           +E_N[ell(B-b)^2]+S_B,                       (RHP14)

where ell is exactly

    ell=ell_0 +(W-V).grad log k(W)/tau -1/(tau z),

and S_B is the literal birth integral of (B-b(F))^2. The output
derivative of b cancels by conditional centering. No derivative
of b is estimated. The field B is time dependent; its derivative
is already included in D_(gK)B.

Apply RHP9 to the test r=B-b and retain the nonnegative bridge
Gamma term with its correct sign after reversing time. This pays
the bridge's native-field drift by a chosen fraction of
E_N[V_ref(B-b)^2] and C_eta d_j in the critical integrated ledger.
The remaining terminal reaction is still exactly

    -(1/tau)E_N[(W-V).grad log k(W)(B-b(F))^2].          (RHP15)

It has not acquired a sign. The original constant fine budget and
native field fidelity give

    V_B<=2R+2E_N|B-I|^2,

so the prescribed finite fine ranges have the usual bounded
integrated budget when d_j M is controlled. The source and final
faces of RHP14 must still be kept in any proposed resolution.

## RHP7. Precise remaining issue and provenance

The new estimates show that the compensated fixed-output field
current is paid by an available favorable kernel potential, rather
than by an absolute posterior-score clock. They do not show that
RHP15 is paid. Substituting the receiving field B(t,X,W) also leaves
its actual spatial transport term; the native value-swap estimate
alone does not remove that term.

In the opposite-color ledger, the potential contains
ell(z_0)+ell(z_1)-bar_ell and the complete source/denominator faces
of RBE24. Replacing D^2 by one merely returns the old risk identity.
In the conditional-variance ledger, the terminal k selection remains
RHP15. Neither rewriting is claimed to resolve the target.

The half-kernel subsolution and signed absorption were derived by
this author after /root requested a compensated two-copy field test.
Repo_setup independently pointed out the horizon-averaging
improvement RHP8--10 while auditing RBE. The next concrete step is
to test the SAME-field W-receiver replacement in RHP14--15 with a
genuine future/source transport identity, keeping every endpoint.
