# Growing quadratic: a paid logarithmic contact-displacement estimate

Date: 22 November 2026. Author: `/root/contact_envelope`, with the
same-reference propagation identity independently derived by `/root`.
Identifier: **GQL35**.
Status: **written auxiliary theorem; independent audit requested**.
This improves the contact displacement and retained contact resources.
It does not identify the contact law with an original occupation and does
not resolve the unrestricted Hölder target.

## 1. Exact inputs and fixed-stage hypotheses

Use the global phase-envelope theorem
`contact_global_envelope_regularisation_and_deficit_price.md`, exact
`6f43b8bd441121bb327946470e9a6a07cb2aa831`, and RCL35
`root_reference_contact_law_at_native_height_scale.md`, exact
`1b815b16f48777651a9a0071bc06e16008e15cb1`.
The latter's stopped-Dynkin implementation was independently reconstructed
in audit `527ef8cc4c3446c3b3f905b40b1ded8aa608fd06`.

Let Y=partial_t+Bz dot grad_z, beta=sigma/2 in (0,1), and gamma=1-beta.
Let Qbar(t)>0 solve Qbar'+B^T Qbar+Qbar B=0 on the physical interval
[t0-h,t0], h>0. Its eigenvalues and velocity block have fixed bounds there.
The obstacle G is the SAME globally bounded field, 0<G<=1, throughout.
At every selected legal genuine contact it satisfies the pointwise inequality

    (Y-L_k)G <= A alpha-B_G,                       (G1)

where A>=0, alpha>0 and B_G>=0. For the native application this is the
time-reversed exponential equation, with its actual full convex birth.
All receivers and any bounded whole-phase extension are as in the input
theorem; source legality is required for the entire quadratic range below.

At a fixed alpha and fixed classical stage, assume the same local C1 time,
C2 phase regularity as the input theorem. Fix q_f>0 and l>0. In reference
elapsed time r in [0,h], set

    v_q=l/h,
    q(r)=q_f exp[-l+v_q r],
    Q(t)=q(t0-t) Qbar(t),
    q_0=q_f exp(-l).                              (G2)

The letter v_q is a scalar growth rate, not a physical velocity.
Define at physical time t

    p(t,z)=(1/2) z^T Q(t) z,
    Gamma=conv_z(p-G),    U=p-Gamma,    delta=1-U.

Choose a Borel attained active representation with contacts y_i, weights
theta_i, and mean z. Put

    e=sum theta_i[1-G(t,y_i)],
    V_Q=(1/2)sum theta_i (y_i-z)^T Q(t)(y_i-z),
    H=sum theta_i[B_G(t,y_i)+D_i(t,z)],
    D_i=int [U-G](t,X_i,V_i+w) k(t,y_i,w)nu(dw).

Thus e>=0, V_Q>=0, H>=0, and the exact contact identity is

    delta=e+V_Q.                                 (G3)

No partial derivative with respect to an envelope parameter is required
for the propagation theorem below.

## 2. The direct time-dependent quadratic identity

For a general C1 positive Q(t), write

    R(t)=Q'(t)+B^T Q(t)+Q(t)B.

The same attainment, localization, local C1,1 and time-Lipschitz proof as
in the input theorem applies. At almost every (t,z), freezing any active
representation gives

    YU(t,z)=sum theta_i YG(t,y_i)
           -(1/2)sum theta_i(y_i-z)^T R(t)(y_i-z). (G4)

Indeed the frozen-representation time derivative and common supporting
gradient give YGamma=sum theta_i Y(p-G)(y_i). The difference between
Yp(z) and its contact average is precisely the negative quadratic
variance in (G4). This uses no differentiability of moving contacts.

For (G2), physical time decreases when reference time increases, so

    R=-v_q Q,
    YU=sum theta_i YG(t,y_i)+v_q V_Q.             (G5)

The collision comparison remains pointwise unchanged. Its sharper form
uses e, before the last relaxation e<=delta in the input theorem:

    sum theta_i L_(k_i)U(y_i)
         <= L_lambda U(z)+C0 q(r)^beta e^gamma,   (G6)

where C0 depends only on d,sigma,Lambda-lambda and the fixed bound on
the velocity block of Qbar. Full receiving gaps retain their signs.
Combining (G1), (G5), (G6), and delta=e+V_Q gives

    (-Y+L_lambda)delta
         <= A alpha+C0 q^beta e^gamma+v_q(delta-e)-H.

Since (-Y)q=v_q q along the reference orientation,

    (-Y+L_lambda)(delta/q)
         <= A alpha/q + C0 (e/q)^gamma
                         -v_q(e/q)-H/q.          (G7)

The apparent variance growth is canceled EXACTLY by differentiating the
normalization 1/q. The remaining price concerns actual contact deficit e,
not total envelope deficit delta.

## 3. A uniform scalar bound and the true stopped law

For a>=0,

    C0 a^gamma-v_q a <= K v_q^(-gamma/beta),
    K=beta C0^(1/beta) gamma^(gamma/beta).         (G8)

For C0=0 take K=0. For C0>0 this follows by maximizing at
a=(C0 gamma/v_q)^(1/beta). Thus (G7) is a linear upper Dynkin
inequality for delta/q, with the full H/q term retained.

Use one constant kinetic reference with elapsed time r, physical time
t0-r, phase drift -Bz and stable velocity row lambda. Stop it at
tau=min(h, first source exit from O), where all live contacts over O
are legal for every q in [q_0,q_f]. At a jump exit use the TRUE global
value delta(t0-tau,Z_tau) of this time-dependent envelope. For the
Dynkin statement freeze

    V_stop=delta(t0-tau,Z_tau)/q(tau)

after exit. No zero exterior value or final-q re-evaluation is substituted.

Suppose the initial source is a probability or subprobability and

    E F(t0,Z0)<=C_H,      G=exp(-alpha F/2), F>=0

at that actual initial law. Then E delta(t0,Z0)<=alpha C_H/2. Applying
the fixed-stage stopped Dynkin argument to (G7)--(G8) yields

    E V_stop + E int_0^tau H(t0-r,Z_r)/q(r) dr
      <= alpha C_H/(2q_0)
         + A alpha (1-exp(-l))/(q_0 v_q)
         + K h^(1/beta) l^(-gamma/beta)
      =: E_alpha.                                (G9)

The corresponding bound at every smaller horizon r<=h follows by stopping
at r while retaining the SAME q(u) schedule and v_q. Its right-hand side
is no larger than E_alpha.

Multiplying (G9) by q_f gives the explicit terminal bound

    E [(q_f/q(tau)) delta(t0-tau,Z_tau)]
      + q_f E int_0^tau H/q(r) dr
      <= (alpha C_H/2) exp(l)
        + A alpha h (exp(l)-1)/l
        + K q_f h^(1/beta) l^(-gamma/beta).       (G10)

Because q(tau)<=q_f, this controls the ordinary true stopped deficit and
the unweighted integral of H as well. On live terminal paths q(tau)=q_f.
It does NOT claim control of delta evaluated with q_f at an earlier exit;
the actual time-dependent exit value is the one displayed.

Justification of Dynkin: the varying positive quadratic still gives the
same fixed-stage local space/time regularity. The mollified affine-drift
commutator tends to zero, while the constant stable operator commutes with
convolution and its full tail is controlled by global boundedness divided
by the fixed q_0>0. Positive-time reference densities remove the a.e.
exceptional set; the nonnegative H/q term passes by Fatou. First use compact
source stops and then exhaust O, retaining true jump-exit values. These are
exactly the hypotheses and limiting order checked for RCL35. The q range
is fixed before each classical-stage argument, however large its constants.

## 4. Vanishing contact displacement and paid full resources

On the live reference law at each r<=h, (G3) and (G9) imply

    E sum theta_i |Qbar(t0-r)^(1/2)(y_i-Z_r)|^2
       <= 2 E[delta(t0-r,Z_r)/q(r)] <=2 E_alpha.   (G11)

The time-integrated bound has an additional factor h. Thus the genuine
contact lift is a mean-preserving phase perturbation of its SAME reference
law with a quantified quadratic displacement. It is not an original-law
claim. The full original contact birth and receiving gap are paid in the
stronger weighted form int H/q<=E_alpha.

If B_G is the exponential birth, the elementary inequality used in RCL35
gives Gamma_k(G)<=4B_G at every contact. Hence

    E int_0^tau sum theta_i Gamma_(k_i)(G)(y_i)/q(r) dr
       <=4 E_alpha.                              (G12)

For a weighted ABSOLUTE original drift bound, assume additionally the
exact native equation

    (-Y+L_k)G=-alpha G A_original/2+B_G,
    |A_original|<=A

at the selected contacts. Then its weighted absolute drift is bounded
by E_alpha+(A alpha/2) int_0^h dr/q(r). This corollary does not follow
from the one-sided inequality G1 alone. All original generator evaluations
use the actual contact rows and complete receivers.

An unscaled original-height estimate still requires a positive contact
floor G>=c_*. Under that premise it is at most 2q(r)E_alpha/(alpha c_*)
at a fixed live time. This quantity need not be structural when q/alpha
grows. The theorem does not silently replace small scaled height by bounded
original height.

## 5. Explicit logarithmic schedule and legal-domain order

Fix c>0 and r_*>=0 with c+r_*<1. For 0<alpha<1 set

    q_f=alpha^(r_*),
    l=c log(1/alpha),
    q_0=alpha^(r_*+c).                            (G13)

For fixed h and structural C_H,A, (G9) becomes

    E_alpha <= C alpha^(1-r_*-c)
                [C_H+A h/l]
                 +K h^(2/sigma)
                       [c log(1/alpha)]^(-(2-sigma)/sigma). (G14)

It therefore tends to zero. In particular the live genuine-contact law
converges in the stated quadratic transport cost to its constant-reference
carrier, uniformly over this bounded time slab. Its complete weighted
birth, receiving gap and original jump energy also tend to zero. This
is stronger than the previously bounded physical displacement estimate.

All these statements are first proved at fixed alpha and classical stage.
The smallest quadratic q_0 places individual contacts over bounded O in
a ball of radius C alpha^(-(r_*+c)/2). Choose the classical source domain
to contain that ball BEFORE taking its stage limit. If a native exponential
floor is claimed, check the literal alpha F formula on this ball. Native
polynomial barriers of exponent beta_P<min(1,sigma) contribute
alpha P=O(alpha^(1-(r_*+c)beta_P/2)); the logarithmic sharp-barrier term
listed in RCL35 also remains bounded. These checks alone do not supply an
unspecified approximation or spatial extension.

With r_*=0 the final quadratic is fixed and the leading displacement
upper bound is an inverse power of log(1/alpha). With r_*>0 the final
quadratic tends to zero as well; the same normalized displacement bound
still holds. Neither case gives uniform original height for free.

## 6. Optional parameter identity, and what remains open

At a fixed (t,z), define delta(q)=1-U_q using Q=q Qbar. Its barycentric
formula is an infimum of affine nondecreasing functions of q. Therefore
delta(q) is nondecreasing and concave. At a q-differentiability point,
freezing any active representation gives

    q delta_q=V_Q,
    e=delta-q delta_q.                            (G15)

This explains the Hamilton--Jacobi parameter calculation motivating the
schedule, but (G4)--(G10) do not rely on differentiating along a possible
nondifferentiability locus in q. A deterministic varying quadratic and
the established time-envelope argument suffice.

The unresolved interface is the transport current of the genuine-contact
selection or a paid comparison with the original trajectories. Vanishing
quadratic displacement and full contact energy do not by themselves imply
total-variation overlap of contact laws, nor justify substituting close
phases into the changing native field. The audited periodic-stripe example
continues to warn against such a contact-only conclusion. The additional
full original PDE/source-law information must enter explicitly.
