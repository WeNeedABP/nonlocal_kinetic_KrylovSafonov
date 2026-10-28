# Markovization is an additional premise for a graph-law route

Date: 2026-10-28. Author: /root/label_rigidity.
Status: primary-source scope check; this route is parked.

The tempting argument is to replace a whole monokinetic kinetic law by a
strong Markov law with the same one-time phase marginals, then use the
graph V=b(t,X) to regard X alone as a continuous Markov process. Neither
the replacement nor a usable one-dimensional classification has been
established under the exact measurable stable-comparable hypotheses.

Two directly inspected primary sources do not supply the replacement:

* G. Brunick and S. Shreve, *Mimicking an Ito process by a solution of a
  stochastic differential equation*, Annals of Applied Probability 23
  (2013), 1584--1628, Theorem 3.6 and the discussion on pages 1586 and 1596,
  https://www.math.cmu.edu/users/shreve/MimickingItoProcess.pdf . Their
  general mimicking construction is a weak SDE solution; it is not asserted
  to be strong Markov without additional conditions. Moreover its driving
  processes are continuous Ito processes, not the present jump laws.
* A. Bentata and R. Cont, *Mimicking the marginal distributions of a
  semimartingale*, arXiv:0910.3992v5, Assumptions 1--3 and Proposition 1,
  https://arxiv.org/pdf/0910.3992 . Their jump-process Markov construction
  uses spatial continuity of the projected characteristics and a
  nondegenerate diffusion or full-state stable component. Neither spatial
  continuity nor full-state nondegeneracy is available for the kinetic
  phase process: its jumps affect velocity only.

Preserving the stable martingale characteristics in a merely Borel
superposition construction would still not prove the strong Markov property.
Conversely, choosing an arbitrary strong Markov selection need not preserve
the prescribed one-time marginals or their graph support.

Even an independently justified Markov replacement would leave a second
obligation: physical time makes the position law time-inhomogeneous. The
following example retains a genuine velocity martingale and even jumps.
Let tau be exponential with rate lambda and S an independent symmetric
sign. Set

    V_t=1+(S/2) 1_(t>=tau),
    X_t=t+(S/2)(t-tau)_+.

Use the natural filtration in which S is revealed only at tau. The sole
velocity jump has conditional mean zero, so V is a bounded martingale;
its jump compensator is

    lambda 1_(t<=tau) dt [delta_(-1/2)+delta_(1/2)]/2.

It is increment-even and absolutely continuous in time. Meanwhile X is
continuous and strictly increasing, with derivative V, and for dt times P
almost every (t,omega),

    V_t=b(t,X_t),
    b(t,x)=1/2 if x<t,  1 if x=t,  3/2 if x>t.

The position process is time-inhomogeneous Markov at deterministic times.
On x=t it has
the memoryless exponential residual waiting time followed by an independent
sign choice. On either side of that line it has the deterministic future
with the indicated speed; it never returns to the line.

It is NOT strong Markov in its usual right-continuous filtration. The
departure time tau is a stopping time (it is the first departure from the
closed space-time diagonal). At tau the state still equals X_tau=tau, but
the right germ reveals the departure sign and the immediate outgoing
speed. Restarting the deterministic-time transition kernel from (tau,tau)
would instead impose a new exponential waiting time. This is precisely the
failure of the strong Markov property. The example must therefore not be
used to refute a classification of continuous strong Markov processes.

This example has only one finite jump channel, and its quadratic source
vanishes after departure. It therefore violates the target stable lower
bound, rather than refuting any actual-law exclusion established here.
It does show that ordinary Markovity, martingale velocity, and increment
evenness do not alone supply the needed classification.

There is a related logical gap even if the PHASE process has been made
strong Markov. The relation V=b(t,X) is known only at deterministic times
outside a dt-null set. It need not hold at the jump stopping times. Thus
the phase strong Markov property plus that relation yields at most an
ordinary position Markov statement at the good deterministic times; it
does not automatically make X strong Markov. The displayed example makes
the distinction concrete: its phase is a standard piecewise deterministic
strong Markov process, while its continuous position projection loses
strong Markovity at departure.

No Markovization or classification conclusion is used by the actual-law
lemmas proved elsewhere in this window.
