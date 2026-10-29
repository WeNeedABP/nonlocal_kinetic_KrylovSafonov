# A local L1 marginal-flow patch already excludes the stable label

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: auxiliary positive criterion, conditional on an explicit geometric
premise for the reference MARGINALS. It does not establish that premise for
the unrestricted failure law.
Dependencies: the geometric proof in source_l1_ordered_flow_criterion.md
(LOF), and RLD2/RLD4 in rank_local_density_exclusion.md, frozen RLD blob
b73a9df44e28a7ab6fe24439c0e070482d0aeb7b. No martingale assertion is made
under a future-dependent staying event or a reference submeasure.

## LFS1. Precise local criterion

Let X be real, continuous, and adapted, V adapted and cadlag, X'=V pathwise. Assume
its actual velocity jump compensator on an open time interval J has density

    lambda |w|^(-1-sigma) <= K_t(w) <= Lambda |w|^(-1-sigma),
    0<sigma<2, 0<lambda<=Lambda.

Let I be an initially measurable binary tag and assume
I=chi(t,X_t), dt times P-a.e. Write mu_i(t) for the unnormalized tagged
spatial marginals. Suppose there are an open coordinate interval A, an
open spacetime set U, and a deterministic ordered map

    T:J times A -> U,       T(t,a)=(t,Phi(t,a)),

which is a jointly locally bi-Lipschitz homeomorphism. Thus each Phi(t,.)
is increasing onto U_t and its inverse Psi(t,.) is jointly locally
Lipschitz on U. Suppose also there is rho in L1(A), rho>=0, such that

    integral_a^b rho>0 for every a<b in A,            (LFS1.1)
    nu_t=Phi(t,.)_#(rho(a)da) <= mu_1(t), a.e. t,    (LFS1.2)

and the tag-0 occupation is locally absolutely continuous on U:

    mu_0(t,dx)dt |_U = rho_0(t,x)dt dx |_U.           (LFS1.3)

Then

    integral_J mu_0(t,U_t) dt=0.                     (LFS1.4)

In particular the hypotheses are impossible if the tag-0 occupation gives
positive mass to U. Full support of tag 0 at almost every time implies
that positive-mass premise for every nonempty U as above.

The reference measures nu_t are only marginal submeasures. They do not
need to arise from a fixed subset of reference trajectories, and the
actual tag-1 paths need not follow Phi. Conversely, (LFS1.2) cannot be
inferred merely from an absolutely continuous component of mu_1 without
constructing the specified family. It is an explicit hypothesis.

## LFS2. Geometric conclusion at ordinary L1 regularity

Pull back the tag-0 occupation by T^(-1). It has a density beta_0 because
T maps Lebesgue-null sets to Lebesgue-null sets. The pullback of nu_t dt is
rho(a)dt da. Both inherit the actual spatial tag, so

    beta_0(t,a)rho(a)=0, dt da-a.e.

Consequently, for almost every tag-0 path,

    rho(Psi(t,X_t))=0 for a.e. t with (t,X_t) in U.   (LFS2.1)

On each connected component C of the open path-time set
{t:(t,X_t) in U}, the coordinate path Z_t=Psi(t,X_t) is locally
absolutely continuous. LOF3's elementary null-image argument gives
constancy of the reference rank F(Z_t), F'=rho. Since rho has full
support in A, F is strictly increasing, so

    Z_t=a_C is constant on C,
    X_t=Phi(t,a_C), t in C.                          (LFS2.2)

For clarity, the key lemma uses only the Lusin-N property of Z: if
Z crossed an interval carrying positive rho mass, every point of the
positive-measure set {rho>0} in that interval would be attained at a time
in the null set {t:rho(Z_t)>0}. An absolutely continuous Z cannot map a
null set onto that positive-measure set. No composition chain rule for
F(Z) and no density product estimate is required.

## LFS3. Positive occupation produces a fixed staying event

If the left side of (LFS1.4) were positive, then for some deterministic
s in J,

    P(I=0,(s,X_s) in U)>0.

Use a countable compact exhaustion of U around time s, path continuity,
and a countable sequence of positive deterministic lengths decreasing
to zero. They provide deterministic t0<t1 in J and a positive-probability
event E on which I=0 and (t,X_t) remains in U for every t in [t0,t1].
One can additionally require that the path graph lie in one fixed compact
subset of U; this is only useful for localization, not for conditioning.

By LFS2, on E

    a=Psi(t0,X_t0),     X_t=Phi(t,a) for all t in [t0,t1].
                                                               (LFS3.1)

The variable a is F_t0-measurable wherever Psi(t0,X_t0) is defined; assign
one fixed default a_* in A outside U_t0. Thus a is defined and past-known
on the whole probability space. E itself may reveal the future and is
never used as a change of law.

## LFS4. A past-known cadlag velocity path without assuming Phi differentiable

The jointly Lipschitz flow need not have a classical velocity derivative
at every point. We do not impose one. Let G be a countable dense subset
of [t0,t1] including its endpoints. Let D_c be the standard Borel subset
of cadlag paths w with no terminal jump at t1. The map

    R times D_c -> R^G,
    (x0,w) |-> (x0+integral_(t0,q) w_r dr)_(q in G)    (LFS4.1)

is Borel and injective. Equality of the dense samples gives equality of
the continuous indefinite integrals; right derivatives recover w before
t1 and terminal continuity recovers w(t1). By the Lusin--Souslin theorem
already checked in RLD4/RLD5, the image and inverse are Borel.

The vector (Phi(q,a))_(q in G) is F_t0-measurable. Apply the inverse of
(LFS4.1) when this vector is in its image, and assign the zero velocity
path otherwise. This constructs an F_t0-measurable cadlag path W on
[t0,t1]. The actual V has no jump at the fixed terminal time t1, because
its jump compensator is absolutely continuous in time. On E, (LFS3.1)
and injectivity therefore yield

    V_t=W_t for every t in [t0,t1].                  (LFS4.2)

This reconstruction never differentiates Phi at a parameter where its
ordinary time derivative might fail to exist, and never uses E to define
W. Only the path values at the past-known parameter a are used.

## LFS5. Persistent diffuse activity contradicts coincidence

RLD2 applies to W. A brief reconstruction is useful: every jump time of
an F_t0-known cadlag path W belongs to a countable predictable time set.
The actual diffuse-time compensator charges that set zero, so V has no
jump at any jump time of W, almost surely. On the coincidence event in
(LFS4.2), V would thus have no jump at all in (t0,t1).

But jumps with epsilon<|w|<1 have rate at least

    lambda integral_(epsilon<|w|<1)|w|^(-1-sigma)dw ->infinity.

Their no-jump probability on the fixed interval is at most the
exponential of minus that rate times t1-t0. Letting epsilon decrease to
zero proves that the full no-jump event has probability zero. Therefore
P(E)=0, contradicting its construction. This proves LFS1.4.

## LFS6. What has and has not improved

This replaces RLD's dual Lp premise by ordinary L1 absolute continuity
for the observed tag plus a regular ordered coordinate representation
for a full-support reference marginal submeasure. No L2 density is
required, and no density or flow regularity is needed outside U. The
reference density rho may be unbounded and outside every Lp, p>1.

The price is geometric: arbitrary time-dependent L1 tagged densities
are NOT shown to possess the jointly bi-Lipschitz coordinate map. A
quantile map exists formally under nonatomic full support, but its
joint Lipschitz bounds do not follow from those assumptions. Dini label
risk does not supply those bounds by itself. Establishing some such
ordered marginal-flow patch for the actual sharp failure law, or proving
a weaker null-image property adequate for LFS2, remains the next positive
research obligation on this route.
