# A two-sided native control gap pays normalized final counts conditionally

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **NCG**, version 1.
Status: proved auxiliary conditional work estimate, independent audit
requested. This extends PCB's native-source averaged interface to a
pointwise SAME-reward gap. The original control radius is not enlarged.

## 1. Exact difference from the inherited PCB statement

PCB17 already proves

    E[(1+N_l(H)/kappa_l) int A_gF dt]<=C d_j

for its original source, fixed upper Bellman field and actual additive
channels, uniformly in their growing rates. Its proof uses native
polynomial count estimates and tag-blind splices. It does not state a
bound from every starting phase with an explicit conditional potential.

Here the right side will instead be a pointwise TWO-SIDED gap Psi(t,z)
for the same future reward. A normalized exponential count is also
permitted. Averaging the result under the original source recovers a
linear native estimate, but the pointwise form is what permits honest
future-work evaluations at new actual receiving faces.

## 2. Two envelopes, one reward, and full limiting curvature

Fix the NGB natural baseline q_s g(v+w)/g(v) and its control margin
r>0; r is the NGB margin, not a channel rate. Put
A(t)=int_t^H a(s)ds. Construct the upper Bellman sequence V_n^+ for
the reward a theta_tilde, and another upper sequence C_n for the
complement reward a(1-theta_tilde), using exactly the same original-even
control ball |b|<=r on the same expanding annuli E_n. The smooth convex
penalties are the same as in NGB. Define

    V_n^-=A-C_n,       Psi_n=V_n^+-V_n^-=V_n^++C_n-A.

The zero control has zero penalty, so, with U the SAME baseline value,

    0<=V_n^-<=U<=V_n^+<=A,       0<=Psi_n<=A.          (NCG1)

The lower envelope is therefore not constructed with a different
future reward or a different physical law. The complement is only a
convenient construction of the infimum for the original reward.

Let D_q=T+L_q^g be the full natural generator. At every classical
cutoff the common reward cancels EXACTLY:

    D_q Psi_n=-(J_n^++J_n^-),
    J_n^++J_n^- >= (r/2)K_n-C epsilon_n,
    K_n=int_(E_n)(|D_gV_n^+|+|D_gV_n^-|)nu(dw).       (NCG2)

Here D_g and nu are exactly NGB5--6; in particular the factor one-half
in the original-even control action is retained. The second Hamiltonian
equals J_n(C_n) since the Hamiltonian is even and D_gA=0.

NGB's construction for the complementary decoder has the same fixed
native modulus and compact convergence. Write the limits as F^+, F^-
and Psi=F^+-F^-. Define the FULL mark work

    K(t,z)=A_gF^+(t,z)+A_gF^-(t,z),
    A_gf=int |D_gf(w)|nu(dw).                        (NCG3)

Both limiting fields remain between zero and A. The original source
has E Psi(S,Z_S)<=C d_j because both complementary Bellman source
estimates use the unchanged NLA binary fidelity. No new source is chosen.

## 3. Conditional work under one interior finite-channel shift

Suppose b is original-even, |b|<=r/2, and its natural absolute mark
rate is bounded by a finite constant on the fixed horizon. It may be
predictable; it is not required to lie on E_n. The actual q_s+b law
can be constructed by its finite-rate marked perturbation. At the
classical stage,

    D_(q+b)Psi_n=-(J_n^++J_n^-)+L_b^gPsi_n.

On E_n,

    |L_(b 1_E_n)^gPsi_n|<=(||b||_infty/2)K_n.

Outside E_n, use 0<=Psi_n<=1 and the full finite natural b rate:

    |L_(b 1_(E_n^c))^gPsi_n|
       <=int_(E_n^c)|b(w)|g(v+w)/g(v)nu(dw)=:e_n(t,z).

For every fixed such law, e_n decreases to zero and is dominated by
its finite rate bound. Dynkin from ANY (t,z) to H, where Psi_n(H)=0,
therefore gives

    (r/4)E^b_(t,z) int_t^H K_n ds
       <=Psi_n(t,z)+C epsilon_n H
                         +E^b_(t,z)int_t^H e_n ds.

Pass first at this fixed actual law: dominated convergence removes
the channel tails; compact convergence and full-mark Fatou give

    E^b_(t,z) int_t^H K(s,Z_s)ds <=(4/r)Psi(t,z).       (NCG4)

The constant is independent of the channel rate. A large rate is
harmless here when its coefficient perturbation remains inside r/2.
No derivative of the rough coefficient, no receiver-to-parent occupation
comparison, and no native-source estimate on the perturbed law is used.

The same finite-stage argument at a stopped terminal time, discarding
the nonnegative terminal Psi, shows that Psi(t,Z_t) is a nonnegative
supermartingale on the baseline. In particular NCG4 at b=0 supplies a
pointwise future-work potential bounded by C Psi.

## 4. A normalized exponential count has a structural likelihood factor

Designate any genuine original-even finite channel a_l(t,z,w) inside
the fixed baseline. Thus 0<=a_l<=q_s and a_l(w)=a_l(-w). Let M_l count
ALL its companion branches, and let N_l<=M_l be any retained marked
subchannel, such as PCB's genuine constant-rate additive branch. Assume
the full natural rate obeys

    ell_l^g(t,z)=int a_l(t,z,w)g(v+w)/g(v)nu(dw)
                              <=C_ch kappa_l.

Put kbar_l=1+kappa_l. Choose a structural c in (0,1] small enough that
c sup q_s<=r/2, and set

    gamma_l=1+c/kbar_l,
    b_l=(gamma_l-1)a_l.                            (NCG5)

This multiplies the ENTIRE original-even channel by gamma_l. The
retained additive branch alone is not tilted as if it were even.
The new original row remains in the r/2 interior control ball, while
the natural perturbation rate is at most c C_ch. The full marked
likelihood from t to H is exactly

    D_(t,H)=gamma_l^(M_l(H)-M_l(t))
        exp[-(gamma_l-1)int_t^H ell_l^g(s,Z_s)ds].       (NCG6)

The compensator factor has structural bounds because

    (gamma_l-1)int_t^H ell_l^g ds<=c C_ch H.

For each fixed l the finite bounded rate guarantees the usual
mean-one marked likelihood; all other physical jumps and the canonical
natural drift remain unchanged. This is an actual law change for the
estimate, not an alteration of the population used in the conclusion.

Since log(1+x)>=x/2 for 0<=x<=1, choose theta=c/2. Then

    exp[theta(N_l(H)-N_l(t))/kbar_l]
        <=gamma_l^(M_l(H)-M_l(t)).

For every nonnegative path functional Z, NCG6 implies

    E_Q[exp(theta Delta N_l/kbar_l) Z]
                         <=exp(c C_ch H) E_(Q+b_l) Z.

Apply this with Z=int_t^H K and use NCG4 to obtain the claimed
CONDITIONAL normalized final-count estimate:

    E_(t,z)[exp(theta Delta N_l/kbar_l)
                        int_t^H K(s,Z_s)ds]
                            <=C Psi(t,z).             (NCG7)

Consequently for every fixed p>=0,

    E_(t,z)[(1+Delta N_l/kbar_l)^p
                        int_t^H K(s,Z_s)ds]
                            <=C_p Psi(t,z).           (NCG8)

The constants are uniform in l and kappa_l. For kappa_l>=1, kbar_l
can be replaced by kappa_l at the cost of reducing theta and changing
the polynomial constants. Keeping kbar_l handles the remaining range.

NCG7--8 also hold conditionally after an original bounded stopping time,
with the count restarted at zero there. One can either condition the
marked likelihood proof or restart the fixed-stage construction. The
right side is always the same Psi at the actual starting phase.

## 5. Raw future work can be evaluated at honest additive receivers

Define the baseline future-work potential

    W_K(t,z)=E_Q,(t,z) int_t^H K(s,Z_s)ds<=C Psi(t,z).

Let R_k be the retained actual additive events after t, with their
TRUE postjump states. Conditional expectation after each R_k and
Tonelli give

    E_(t,z) sum_(t<R_k<=H) W_K(R_k,Z_(R_k))
        =E_(t,z) int_t^H [N_l(s)-N_l(t)]K(s,Z_s)ds.

Thus NCG8 with p=1 yields

    (1/kbar_l) E_(t,z) sum_(t<R_k<=H)W_K(R_k,Z_(R_k))
                                <=C Psi(t,z).         (NCG9)

If the retained branch has exact rate kappa_l and additive density
Gamma_l, marked compensation rewrites this as

    (kappa_l/kbar_l) E_(t,z) int_t^H
          int Gamma_l(w)W_K(s,X_s,V_s+w)dw ds
                                <=C Psi(t,z).         (NCG10)

The receiving expression is the raw future-work potential of the SAME
field and law. It is not the instantaneous A_gF at that receiver.
For kappa_l>=1 the leading factor is bounded below structurally.

The potential W_K is itself a nonnegative baseline supermartingale.
Consequently, if a nonnegative deterministic age kernel, or one fixed
using the event's current history, has integral at most one, averaging
W_K over genuine future descendants after that event costs no more
than its postevent value in NCG9. No kernel selected from future path
values is included in this assertion. This raw-potential statement
is uniform as the age kernel concentrates. An age average of K itself
still has its possible inverse-age cost; NCG9 does not remove it.

## 6. Native use and exact scope

Averaging NCG7--10 under the original product-born source gives C d_j
with the same fixed two-sided envelope pair. No row outside the original
control ball is covered, and the radius is not renewed by a sequence
of shifts. In particular NCG does not establish a constant-reference
future comparison or the native spatial communication theorem.

The genuine gain over PCB17 is the conditional potential Psi(t,z),
available after arbitrary original stopping times and at actual receiving
faces, together with a normalized exponential count whose compensator
stays structural as the channel rate grows. All count designations,
companion branches, receiving velocities and physical tails remain.

## Exact sources

- PCB v1, `baf9ee27beb960309a751597b31b319747d9d51a`, read in full before
  this extension; its aggregate theorem is retained and not rebranded.
- RCG v1, `12f3709e7f7976917d74ed7ddb6dbf1c06d803be`,
  `robust_control_gap_and_contrast_radius_exhaustion.md` in this window:
  exact two-sided gap and remaining-radius algebra.
- NGB v2, `2c07b3240b5265ba83bfe59e03f373e114d57ef8`, and NLA v2,
  `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`: field construction, common
  reward, actual natural law and native source gap.
- SAC v1, `8cb7aba2f85ab5f2476d59afb802e22eeabde1df`, at exactly PCB's
  recorded channel scope: one genuine constant-rate additive branch
  inside a complete even channel with rate at most C kappa_l.

The proposed conditional gap/count mechanism was suggested by /root;
the finite-annulus passage, normalized exponential form and literal
receiver future-potential identities are detailed here.
