# The whole multiplicative source reduces closure to one base entropy commutator

Date: 2026-11-02. Author: /root/signed_current, following /root's request
to isolate the base criterion. Status: exact actual-law reduction and
pressure comparison; independent audit requested. No base strong Markov
property, source germ trace, or transport renormalization is assumed.

## BCR1. Normalize the multiplicative old population

Use MCG's SAME physical law, finite A channel of rate lambda and even
compact mark probability Gamma, G=2^(N_A), b=G_pre at every A birth.
Let m and n_h be its full phase old and exponential-recent populations.
Their base projections and velocity fluxes are

 mu_t(dx)=E[G_t delta_(X_t)(dx)],
 nu_h,t(dx)=E[Z_h(t)delta_(X_t)(dx)],
 J_mu,t(dx)=E[G_t V_t delta_(X_t)(dx)],
 J_nu,t(dx)=E[Z_h(t)V_t delta_(X_t)(dx)].

All identities are on a fixed buffered horizon with the inherited
bounded-jump/weighted moment assumptions. Position does not jump.
Projection of the whole receiving source is EXACTLY lambda mu:
its true mark changes velocity but not position. Hence

 partial_t mu+div_x J_mu=lambda mu,
 partial_t nu_h+div_x J_nu=lambda mu/h-nu_h/h.        (BCR1)

No velocity observation or state-operator error occurs in BCR1.
Set

 M=e^(-lambda t)mu, N=e^(-lambda t)nu_h,
 J=e^(-lambda t)J_mu, JN=e^(-lambda t)J_nu,
 a_h=1/h+lambda, kappa_h=lambda/(1+lambda h).

Then mass(M_t)=1, 0<=N<=M/h, and

 partial_t M+div_x J=0,
 partial_t N+div_x JN=a_h(kappa_h M-N).             (BCR2)

The initial recent population is zero. These are exact base measures
and actual fluxes, not a postulated base transition kernel.
Integrating BCR2 also gives the explicit bounded recent mass
mass(N_t)=kappa_h[1-exp(-a_h t)]<=lambda.

## BCR2. The graph premise identifies a renormalization problem

If the ordinary actual phase law is supported on the graph v=u(t,x),
both weighted measures have that same graph support. Their velocities
therefore give J=u M and JN=u N. Formally their ratio r=N/M would obey

    (partial_t+u.grad_x)r=a_h(kappa_h-r).            (BCR3)

With r(0)=0 this formal equation would give a spatially constant
relaxing ratio. That conclusion REQUIRES renormalization or uniqueness
for the nearly incompressible transport pair (u,M). For a singular
M and merely Borel u, BCR2 alone does not prove it. In particular an
ordinary graph at deterministic occupation times does not identify
the post-source base continuation at a velocity-jump Palm state.

For a compact hyperplane carrier E, rather than a global graph, BCR1--2
still hold and the carrier contradiction below still applies. Only
the simple factorization J=uM,JN=uN is then unavailable globally.

## BCR3. Exact spatially observed entropy with all faces

Let gamma_S be the spatial Gaussian of covariance S^2 I and convolve
ALL four base measures in BCR2 with this same kernel. Write M_S,N_S,
J_S,JN_S and r_S=N_S/M_S. Smoothness and the finite fixed-h cap justify
the entropy identities, first with ordinary compact cutoffs and then
with their moment-controlled exhaustion.

Use the centered convex entropy

 Psi_kappa(r)=psi(r)-psi(kappa)-log(1+kappa)(r-kappa).

It is nonnegative and differs from psi by affine terms, so it has
the same relative transport current. Define

 H_(h,S)(t)=integral M_S Psi_kappa_h(r_S),

 C_(h,S)(t)=integral [JN_S-r_S J_S].grad_x log(1+r_S),

 D_(h,S)(t)=integral M_S(r_S-kappa_h)
                                log[(1+r_S)/(1+kappa_h)].       (BCR4)

The reaction in BCR2 is affine and commutes with this observation.
The exact identity is

    d_t H_(h,S)=C_(h,S)-a_h D_(h,S).                (BCR5)

There is no hidden collision term, velocity-noise current, Gaussian
future-clock heat loss, or source-observation error in BCR5. The
remaining C is precisely the base transport commutator.

Convexity gives pointwise

 (r-kappa)[psi'(r)-psi'(kappa)]
       =D_psi(r||kappa)+D_psi(kappa||r)
       >=Psi_kappa(r).

Thus D_(h,S)>=H_(h,S). Integrating on [t0,t1] retains BOTH faces:

 integral_(t0)^(t1) C_(h,S)
   =H_(h,S)(t1)-H_(h,S)(t0)
                       +a_h integral_(t0)^(t1) D_(h,S).        (BCR6)

For a smooth nonnegative time test chi compactly supported in the
working strip, the equivalent identity is

 integral chi C_(h,S)
       =-integral chi' H_(h,S)+a_h integral chi D_(h,S). (BCR7)

One cannot discard the initial face on an arbitrary interior strip.
If the weights begin at t=0 with Z_h(0)=0, however,

 H_(h,S)(0)=Psi_kappa_h(0)=kappa_h-log(1+kappa_h),

which is bounded independently of h,S. The final face is nonnegative.

## BCR4. A sufficient closing bound and the forced divergence

With zero initial recent weights, BCR6 implies

 a_h integral_0^T H_(h,S)
        <=integral_0^T C_(h,S)+kappa_h-log(1+kappa_h). (BCR8)

Consequently the following bound would suffice for closure:

 for every small h, a sequence S_j decreasing to zero with
       limsup_j integral_0^T C_(h,S_j)<=C/h,         (BCR9)

where C is independent of h. Lower semicontinuity of generalized
relative entropy on the time/base measure space gives the corresponding
uniform bound for the exact-base H_h. In fact common spatial
convolution contracts this entropy, so its fixed-h values converge
to H_h; only the lower direction is required in BCR8.

Under the inherited positive compact hyperplane-carrier premise,
MCG/WSA's actual whole-source escape gives nu_h(E)-->0, while its
narrow limit has base source lambda mu(E)>0. Normalization by the
fixed continuous factor exp(-lambda t) preserves these assertions.
Thus N_h(E)-->0 and its narrow limit lambda M has positive E mass.
Uniform psi entropy relative to the ONE fixed M would imply weak-L1
compactness, contradicting these two facts. Centering changes the
integrated entropy by bounded affine mass terms. Hence

    integral_0^T H_h(t)dt --> infinity.              (BCR10)

Therefore a law satisfying the carrier premise must have an unbounded
positive base commutator at precisely the critical scale:

 lim_(h decreasing to zero) liminf_(S decreasing to zero)
                 h integral_0^T C_(h,S)=+infinity.  (BCR11)

The order in BCR11 is fixed h first. It follows from BCR8 and BCR10;
it does not claim a pointwise-in-time current limit or exchange h,S.
BCR9 contradicts this necessary behavior. The reduction is cleaner
than an observed full-phase criterion, but the upper bound BCR9 is
not proved here.

## BCR5. The multiplicatively tilted law is an actual equivalent law

The process L_t=exp(-lambda t)G_t is a positive martingale of mean one.
On a fixed horizon it defines an equivalent path law Q. Its density
at each earlier time is L_t. Under Q the selected A intensity is
2lambda with the SAME mark Gamma; the other categories retain their
actual predictable compensators. Thus its total physical row is the
original row plus the fixed A row, on the same original history
space. Increment evenness, the stable lower floor and a structural
upper bound remain valid; all required bounded-jump moments are
paid by MCG2 and Holder. No source Palm path is substituted.

The measure M is the ordinary Q base law. Define the actual bounded
history label

    B_h(t)=Z_h(t)/G_t,       0<=B_h<=1/h.

Then N_t=E_Q[B_h(t)delta_(X_t)], JN_t=E_Q[B_h(t)V_t delta_(X_t)].
The label decays as B'_h=-B_h/h between A events and at an A event

    B_h,post=(B_h,pre+1/h)/2.                       (BCR12)

Its Q predictable scalar drift is a_h(kappa_h-B_h). The mark is even,
so its jump covariance with the velocity martingale has conditional
mean zero. These are genuine scalar identities; they do not imply
conditional independence of B_h and V given position.

All ordinary graph/null-set premises carry to Q by equivalence.
Thus the already established actual pressure constructions PPA/MEC/WCP
can be applied to Q with their precise moment and proper-class scopes.
This is the correct old-law change for the comparison below.

## BCR6. The base commutator and pressure have an exact covariance interface

For clarity take scalar position and velocity, and let Y=X+S Z with
an independent standard Gaussian Z under Q. At a given observed x,
all conditional covariances below use this ONE posterior Q law. Then

 r_S=E[B_h|Y=x],
 JN_S-r_S J_S=M_S Cov(B_h,V|Y=x),
 partial_x r_S=Cov(B_h,X|Y=x)/S^2.                (BCR13)

Therefore the exact base current is

 C_(h,S)=integral M_S
       Cov(B_h,V|Y) Cov(B_h,X|Y)
                                  /[S^2(1+r_S)] dx.           (BCR14)

The higher-dimensional version uses the corresponding covariance
vectors and their scalar product. BCR14 preserves the signed nature
of the current; its two covariances need not have a fixed sign.

Use observed rank m=F_S(x), so dm=M_S dx, and write the actual
velocity pressure and tagged pressure as

 pi_S=M_S Var(V|Y),
 pi_B,S=M_S Cov(B_h,V|Y).

Then

    C_(h,S)=integral pi_B,S partial_m log(1+r_S)dm.  (BCR15)

For two conditionally independent posterior copies, the pressure-pair
measure has weight (M_S/2)(V-V')^2. On its off-diagonal part the tagged
pressure is its exact secant integral

    pi_B,S=integral [(B_h-B_h')/(V-V')] d pi_pair,S. (BCR16)

This is precisely where a tag differs from MEC's Lipschitz velocity
entropy. For eta(V), its secant is bounded by Lip(eta). Here B_h is
an age/count label and is not a function of V. Its cap alone does
not bound the secant. A frozen two-point posterior with velocities
+epsilon,-epsilon and labels 1/h,0 has

    Var(V)=epsilon^2,
    Cov(B_h,V)=epsilon/(2h),

so the ratio of tagged to velocity pressure grows as 1/(2h epsilon).
This is an algebraic diagnostic, not a claimed actual kinetic law.

## BCR7. What the paid source pressure does and does not give

Under Q the genuine A source remains bounded-rate and has the same
compact mark law. On its retained bounded-incoming-velocity part,
WSC's actual weighted crossing-clock estimate therefore applies,
with changed fixed constants. The factor b_r/G_t in the normalized
recent label is nonnegative and at most one, so it causes no problem
in a positive source-clock upper bound. The exponential age kernel
turns an O(u^eta) recent-source pressure measure into O(h^(eta-1)),
which is o(1/h). This is a useful available scale.

It does NOT by itself bound BCR15. Equation BCR16 asks for an inverse
velocity gap for the age tag, and BCR15 also pairs that tagged current
with a spatial derivative of the nonlinear ratio. The existing PPA/MEC
velocity-entropy secants pay neither operation automatically. TSL's
tagged Sobolev extension pays its inverse-gap input only on its stated
CIE proper classes; that premise must be checked for the tilted row
and is not available for arbitrary rows.

An actual representation or renormalization argument that pays BCR15
at the WSC scale, retaining its source/reset chronology and the two
entropy faces, would close the carrier contradiction. It must be
proved for this actual age label and tilted old law. No inference
from ordinary base Markovization, from bounded tag values, or from
the velocity-pressure measure alone is made in this note.
