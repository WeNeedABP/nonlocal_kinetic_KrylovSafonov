# One fixed smooth actual subsource can retain the carrier contradiction

Date: 2026-11-02. Author: /root/signed_current.
Status: new fixed-source construction with explicit leakage; independent
audit requested. It changes the retained subsource ONCE, before any age
or observation limit, while leaving the actual process and whole old
population unchanged.

## SLA1. The original flag and the compact carrier

Use TSE's original bounded-jump law, selected finite A channel
q Gamma(w)dw, A count N, flag W=2^(-N), and whole old weight
G=2-W. The old population remains

    m(dt,dz)=dt E[G_t delta_(Z_t)(dz)].

Let E be the fixed compact positive-source spacetime carrier on which
the old conditional velocities lie in

    n(t,x).v=b(t,x),        |n|=1,

with n,b continuous on E. Choose a finite B so the original W-weighted
source on E with |V_-|<=B has positive mass, as in TSE. Positions do
not jump at an A event. All statements below retain the original
postbirth continuation after its ONE true admitted mark.

Let lambda_all be the finite base measure of all original A flag
increments W_-/2. This measure dominates the base mass of every
subsource selected below.

## SLA2. Smooth selection with a fixed small off-carrier leak

Choose delta_0>0 small compared with the original mark radius R0.
Approximate the continuous unit normal n on E by a smooth unit vector
field n_tilde on a neighborhood of E, with error less than
delta_0/(4R0). Such a field is obtained by a continuous extension,
smooth approximation and normalization on a smaller neighborhood
where its norm stays away from zero.

Choose smooth cutoffs with values in [0,1]:

* zeta(v)=1 on |v|<=B and zeta=0 outside |v|<B+1;
* xi is an even scalar cutoff, zero on |r|<=delta_0 and one on
  |r|>=2delta_0.

For every z in E, the admitted mark factor xi(n_tilde(z).w) has a
uniformly positive integral against Gamma. It contains a fixed-size
ball near (R0/2)n_tilde(z), where Gamma has a positive lower bound.
Let L_E>0 be the resulting on-E source mass before adding the
spacetime cutoff below. It is bounded below using the original
positive source with |V_-|<=B.

Fix epsilon with 0<epsilon<L_E/4. By outer regularity of lambda_all,
choose an open, buffered neighborhood O of E inside the normal-field
neighborhood such that

    lambda_all(O\E)<epsilon.

Choose chi in C_c^infinity(O), 0<=chi<=1, with chi=1 on E. At an
actual A event r of mark w retain the birth weight

 b_r^sm=(W_(r-)/2) chi(r,X_r) zeta(V_(r-))
                              xi(n_tilde(r,X_r).w).             (SLA1)

This is a nonnegative actual marked subsource, bounded by W_-/2.
No new jump, receiver, or future path is inserted. Its base source
measure satisfies

    S_sm(E)=L_E,       S_sm(E^c)<=epsilon.            (SLA2)

The second estimate uses support in O and domination by lambda_all.
The entire selection is fixed independently of h, R, S and all
auxiliary clocks. It remains invariant under fresh B/REST tags.

For an on-E birth, incoming velocity belongs to the old hyperplane
and has magnitude at most B+1. If its weight is positive, then

    |n(r,X_r).w|>=3delta_0/4.

Thus on-E receivers retain a fixed transverse gap. The smooth admitted
mark law also has a uniformly positive full-rank weighted moment matrix
wherever the source is active: the fixed mark ball and bounded incoming
velocity give precisely TSE1's argument. The possibly small chi*zeta
factor belongs to the base source rate, not the normalized receiver.

## SLA3. Carrier escape with a leak is enough for entropy divergence

Let n_a^sm be the normalized exponential recent population of SLA1.
Split its actual birth measure into on-E and off-E parts. The on-E
part obeys the same TSE good-path argument, with fixed changed constants,
so its mass on E is at most C a+C exp(-h0/a). The off-E part has total
birth mass at most epsilon; normalization of the age kernel bounds
its entire spacetime recent mass, and therefore its mass on E, by
epsilon. Consequently

    n_a^sm(E)<=epsilon+C a+C exp(-h0/a).              (SLA3)

For the logarithmic mixture built from this ONE source,

    n_[h]^sm(E)<=epsilon+C/log(1/h).                  (SLA4)

All recent caps are preserved: summing the retained weights is at most
1-W, and the old weight is still G=2-W. The source is buffered in time.
The same actual right-continuous postbirth paths therefore give narrow
convergence of the recent measures to S_sm as the age decreases to
zero, for either family.

Fix the velocity observation R and keep the physical base exact.
If the corresponding psi entropies relative to the ONE fixed old
measure m_R were uniformly bounded, superlinearity would give uniform
integrability. A weak-L1 subsequence would have the same narrow limit
S_sm,R. Testing its weak-L1 convergence against the fixed indicator
of E would give S_sm,R(E)<=epsilon by SLA3 or SLA4. But velocity
observation preserves base mass, and S_sm,R(E)=L_E>epsilon.
This contradiction proves the same required entropy divergence.

Thus the exact zero limiting mass on E was stronger than necessary.
A single fixed leak strictly smaller than the on-E receiving mass
does not destroy the contradiction. This is not a moving-neighborhood
argument and does not commute the observation and age limits.

## SLA4. The accepted RATE is a smooth-state factor times W

The actual predictable accepted birth rate is

    g_t=W_(t-) a(t,X_t,V_(t-)),

    a(t,x,v)=(q/2)chi(t,x)zeta(v)
                  integral Gamma(w)xi(n_tilde(t,x).w)dw.        (SLA5)

The function a is one fixed smooth compactly supported function of
(t,x,v), with bounded derivatives of every required finite order.
Differentiation under the mark integral is legitimate because the
marks are compact and xi,n_tilde are smooth. Its constants may depend
on this fixed carrier and cutoff; no uniform estimate over shrinking
O is asserted.

It is essential that g=W a, whereas the whole old weight is G=2-W.
The phase population E[g delta_Z] is NOT thereby a smooth multiple
of m. No identity W=G, or smoothness of the conditional ratio W/G,
is being assumed.

For semimartingale statements use the cadlag version
g_t=W_t a(t,X_t,V_t); its predictable version is the accepted rate
in SLA5, and they agree dt dP-almost everywhere. Ito's formula for
a(t,X,V), the upper even stable row and the finite A flag jumps give,
in the original unconditioned filtration,

    dg_t=b_t dt+dM_t,       |b_t|<=C_a,
    d<M>_t<=C_a dt.                                  (SLA6)

The transport term is bounded because a_x is supported in bounded
velocity. The paired jump drift is bounded by the second derivative
and the finite integral of min(|w|^2,1) against the upper row; the
same estimate pays the squared jump increment. The finite A flag
increment contributes a bounded drift and bracket rate. No regularity
of the actual row is used. The retained full-clock version, including
its scheduled q atoms, is proved separately in SDE.

## SLA5. Source estimates that survive, and one that does not

The fixed-R domination S_sm,R<=C_R m_R survives unchanged by compact
mark moderation and W<=G; it also survives every further common
positive observation. Hence the fixed-R positive psi receiving term
is uniformly bounded by C_R mass(n), as used by PWT/FSC.

The stronger EXACT-E zero-leak estimates TSE9--11 are not silently
imported. With a fixed nonzero leak, their right side does not tend
to zero in the same way. For example, at exact base the on-E log term
costs at most C_R(epsilon+C/H) for the logarithmic family. The off-E
term can be bounded by

    epsilon log(1+C_R mass(n)/epsilon)

using S_sm,R<=C_Rm_R and Jensen on that finite source piece. This is
small when the FIXED epsilon is small, but it is not an O(1/H) bound
as h decreases to zero. The purpose of SLA is the fixed-R carrier
contradiction plus regularity of the actual source rate, with every
changed premise and constant recorded explicitly.
