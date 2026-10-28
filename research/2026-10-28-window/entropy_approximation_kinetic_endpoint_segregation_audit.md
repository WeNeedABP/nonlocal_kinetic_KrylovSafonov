# Independent audit of the actual kinetic endpoint-segregation lift

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Candidate: `entropy_approximation_kinetic_endpoint_segregation.md`, KES1--6,
Git blob `e614956199e10b0b369a82ebf634dc58bb693217`.
Conclusion: **NO_GAP_FOUND**, conditional on the inherited exact nonkinetic
segregation theorem in the scope described below. The result concerns a single
prescribed spatial endpoint, not spacetime occupation or the Holder target.

## A. Inputs actually inspected and audit scope

I read the complete inherited manuscript section `A nonkinetic warning about
arbitrary martingale laws`, including its finite-shell invariant laws,
two-scale limit, singular carrier, actual tagged path limits, and first-reset
argument. I checked the interfaces used here against those actual statements:
all 0<sigma<2, every strict contrast lambda<Lambda, a single increment-even
Borel coefficient, actual cadlag laws with common Haar initial distribution,
and occupation purity on disjoint Haar-null periodic carriers. This audit is
an independent reconstruction of the NEW KES real lift and kinetic lift, not
a replacement for a separate complete audit of every inherited shell lemma.
KES7's external diffusion analogy is not an input and is not audited here.

## B. The real-increment lift and good deterministic time

Each finite-shell process can be run with its original real marks and periodic
coefficient on R. Its circle projection and flag have exactly the inherited
stationary law. Uniform stable truncation estimates give real compact
containment: jumps larger than R cost C T R^(-sigma), and compensated smaller
jumps exceed a comparable displacement with the same order by Doob. The same
estimates at bounded stopping times give cadlag tightness and exclude jumps at
fixed times. Initial representatives are uniformly bounded; possible behavior
at the chosen circle cut causes no difficulty because only the projected
initial invariant law is used before the first reset.

For real compactly supported smooth tests, the shell-tail error is uniformly
bounded by C||phi''|| sum_(j>N)n_j^(sigma-2). Thus continuous limiting generator
identification works on the real path space, also for tests involving the flag.
Small-jump second moments below radius epsilon are O(epsilon^(2-sigma)), so no
continuous velocity martingale is introduced. After the limit, periodic carrier
gluing changes the generator only on zero-occupation sets. This ordering avoids
passing a weak path limit directly through the glued Borel coefficient.

The fixed real reset channel has constant rate q and uniform circle destination.
At its first flip S, ES=1/q and the initial point modulo P is Haar. Optional
sampling is legitimate for real smooth tests because tests and generators are
bounded and ES<infinity. After shifting to S, subtracting the initial integer
multiple P floor(Y_S/P) preserves the periodic generator. The translation is
initially known, and translated tests have bounds uniform in that integer.
The resulting real initial law is exactly uniform on [0,P), with the stated
pure occupation. Fubini supplies a common full-measure set of deterministic
good times for both laws, hence a common good a as large as desired.

## C. Characteristics of the terminal projection and inverse lift

For c=T-t, the identity d(X+cV)=c dV follows by integration by parts. Under
u=tau(t), tau'=c^sigma, a mark w becomes z=cw; hence the density is

    Ktilde_u(z)=c^(-1-sigma) K_t(z/c).

The inverse density is K_t(w)=c^(1+sigma)Ktilde_(tau(t))(cw). These formulas
preserve lambda and Lambda exactly. The difference of the old and transformed
linear truncations is an odd integral on a finite symmetric annulus, so it is
zero at every predictable history by increment evenness. This is the needed
all-order cancellation; it does not require a first moment at infinity.

For every t<T the inverse stochastic integral is ordinary. Its transformed
characteristics give a uniformly bounded expected count of |Delta V|>1 over
[0,T), hence finitely many finite such jumps almost surely. The compensated
|Delta V|<=1 martingale is uniformly bounded in L2 and has a finite almost-sure
and L2 terminal limit. Therefore V has a finite left limit at T. The operational
law has no jump at the deterministic time A, since its jump compensator is
absolutely continuous in operational time. Consequently Y_(tau(t))->Y_A, and
c(t)V_t->0 proves X_T=Y_A. Kinetic transport extends continuously to T because
cadlag V with this finite terminal limit is pathwise bounded on [0,T].

For compact smooth phase tests the transport and nonlocal generator terms are
uniformly bounded; their martingale identities pass to T by dominated
convergence. Defining any admissible coefficient at that single time is harmless.
The independent stable continuation after T supplies a conservative extension.

## D. One common coefficient, any prescribed T, common smooth product data

Stable scaling Y^b_u=bY_(u/b^sigma), b=(A/a)^(1/sigma), preserves the two ellipticity
constants and makes A a common good terminal operational time. The coefficient

    khat_b(x+(T-t)v,(T-t)w)

is one Borel even coefficient for both actual transformed laws. Its state is
exactly the pre-jump terminal projection, since X is continuous. The two periodic
endpoint carriers remain disjoint and Lebesgue-null after scaling.

I checked the initial-density calculation directly. The partition of unity
sum_n h(x+nP_b)=1/P_b gives a smooth compactly supported probability h. With
r uniform on [0,P_b), independently sampled v with density g, and the initial
integer probabilities P_b h(r+nP_b-Tv), the transformation x=r+nP_b-Tv gives
joint density h(x)g(v). The conditional sampling of the integer uses only r,v
and fresh randomness, so it reveals no future nonkinetic noise. Translating the
whole path by its integer multiple of P_b leaves both the coefficient and
endpoint carriers unchanged. Common initial data and common coefficient are
therefore simultaneous, not obtained by separate changes depending on future
paths. Since a may be arbitrarily large, the claimed small-support localization
of initial h and g also follows.

## E. Exact conclusion and limitation

For every prescribed T>0, the construction supplies two actual conservative
kinetic laws with one even stable-comparable Borel coefficient and the same
smooth compactly supported product initial density, whose spatial endpoint laws
are mutually singular and each carried by a null set. Before T, the inherited
label is observed through X+(T-t)V, which still involves velocity. The proof
supplies no spatial label chi(t,X_t) over an interval and no MRP realization or
canonical logarithmic-copy estimate. It therefore refutes a generic fixed-time
spatial-overlap assertion while leaving the target's actual occupation question
unresolved.
